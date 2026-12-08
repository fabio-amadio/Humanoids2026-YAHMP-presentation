# Humanoids 2026 speaker script

## 1. What Matters in Humanoid General Motion Tracking?

Good morning, everyone. I’m Fabio Amadio from Inria Nancy. Today I’ll present our work, *What Matters in Humanoid General Motion Tracking? An Empirical Study*, which I carried out with Enrico Mingo Hoffman.

## 2. Humanoid general motion tracking — examples

Recently we have seen fast progress in general motion tracking for humanoid robots, with many different methods like TWIST, TWIST2, GMT, and ExBody2 being able to track a wide range of motions with a single controller.

## 3. Humanoid general motion tracking — policy structure

These methods share broadly the same structure. The policy observes the robot’s state and the motion reference it should follow. Its actions are mapped to joint position targets, and joint-level PD controllers turn those targets into motor torques. Such policies are trained with reinforcement learning, with rewards for tracking accuracy.

*Reveal the highlighted design choices.*

However, each method has slightly different design choices at different stages, from what actually goes inside the observations and the motion reference to the low-level control settings. Thus, it is hard to isolate the effects of individual design choices by simply comparing full pipelines with one another.

## 4. Empirical study overview

To help guide practitioners that want to build their own motion tracker, we set up an empirical study in which we compared one nominal policy with seven other variants, each changing one factor at a time while keeping the rest of the setup fixed.

We trained our policies to track around 11 thousand retargeted AMASS and OMOMO motions.
Then we compared tracking errors on a separate, smaller test set not seen during training.
We finally deployed the nominal policy and some variants on the real robot to also observe what happens during sim-to-real.

## 5. Motion reference composition

Recent tracking methods do not always include reference joint velocities in the motion command. Our nominal policy includes them, and we compare it with a variant that instead leaves them out.

*Reveal the results and point to the comparison row.*

Excluding reference joint velocities degrades tracking across all metrics.

## 6. Observation history

Next we test how the length of the observation history affects tracking. Our nominal policy uses ten past steps. We test what happens if we remove it or extend it to twenty steps.

*Reveal the table. Follow the two rows.*

Removing history sharply degrades tracking, especially at the base. Going up to twenty steps lowers base errors but raises key-body and joint errors.

## 7. Action formulation

Some methods apply actions around a fixed default posture, while others use residual actions around the reference pose. We compare these two formulations.

*Reveal the results.*

Residual actions modestly improve posture tracking, with mixed results for base tracking.

## 8. Training pipeline

Some humanoid tracking methods use teacher–student training, so we compare it with single-stage PPO. Our nominal PPO setup uses an asymmetric actor–critic. The actor gets deployable observations, and the critic also gets privileged information.

In teacher–student training, we first train a teacher with PPO and privileged observations. We then freeze the teacher and use it to guide a student that receives only deployable observations.

*Reveal the results.*

Teacher guidance yields only modest tracking gains despite the additional training stage.

## 9. Actuation profile — simulation comparison

Recent tracking methods use different PD gains and action scales. In our nominal, mechanics-based profile, we derive the PD gains from reflected actuator inertia, as in BeyondMimic. These gains give us moderate impedance and overdamping. We then select action scales according to each joint's torque limit.
For the alternative profile, we use higher PD gains and a single action scale for all joints, taking the values from previous humanoid tracking methods.

*Reveal the results. Move from the tracking table to the peak torques below.*

The two profiles give comparable tracking accuracy in simulation, but the mechanics-based actuation profile limits torque peaks, particularly in the upper body.

## 10. Actuation profile — real G1 comparison

To compare the profiles on the real G1, we use the same crouch motion for both policies. The mechanics-based profile helps sim-to-real transfer by reducing torque peaks and limiting oscillations.

## 11. Hand-force randomization — training

A policy that tracks well in free space may struggle to sustain contact forces. Inspired by FALCON, we apply random hand forces during training so the policy learns to resist them while tracking the reference.

## 12. Hand-force randomization — arm loading experiment

On the real G1, we then compare policies trained with and without hand-force randomization. Both track the same arm posture while we gradually increase the load on the hand.
The policy trained without hand pushes yields significantly more, even for small weights. With hand-force randomization, the trained policy sustained loads of 5 and 6 kilos.

## 13. Hand-force randomization — box lifting demonstration

In the box-lifting demonstration, only the policy trained with random hand forces managed to complete the lift.
This suggests that training with random hand forces improves the robot’s ability to perform forceful interactions.

## 14. Comparison with TWIST2

To compare our method with an alternative baseline, we retrain TWIST2 with its original code and configuration, using the same training motions and budget as our nominal policy. We then evaluate both on the same held-out test motions.

TWIST2 tracks key-body position a little more accurately, but on every other metric, our nominal policy has substantially lower tracking errors.

## 15. Deployment on the real Unitree G1

*Let the montage play through the continuous tracking sequence and the dancing spin.*

Finally, here are some examples of deploying the nominal policy zero-shot on the real Unitree G1.

Here you can see the sim-to-real transfer, carried out without the need for fine-tuning.

The policy also showed significant robustness to external perturbations and the capacity to adapt to soft ground not seen during training.

In these last clips, the G1 continuously tracks a sequence of reference motions, including walking, crouching, and spinning in place.

## 16. Conclusions

To conclude, these are the design choices that mattered most in our simulation experiments and tests on the real G1.

Including explicit reference joint velocities and a short observation history improved tracking.
For the actuation profile, moderate stiffness and overdamping helped limit torque peaks and oscillations while maintaining good tracking accuracy.
Incorporating random hand pushes during training helps the robot sustain external loads and perform forceful interactions.

## 17. Closing

Thank you for your attention. Any questions?
