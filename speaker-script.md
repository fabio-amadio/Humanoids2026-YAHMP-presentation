# Humanoids 2026 speaker script

## 1. What Matters in Humanoid General Motion Tracking?

Good morning, everyone. I’m Fabio Amadio from Inria Nancy. Today I’ll present our work, *What Matters in Humanoid General Motion Tracking? An Empirical Study*, which I carried out with Enrico Mingo Hoffman.

## 2. Motivation and approach

Recent work has proposed different methods for humanoid general motion tracking, each one coming with their particular architecture. However, when we compare complete pipelines, it’s hard to isolate the effects of individual design choices.

*Reveal YAHMP and follow the blue blocks from top to bottom.*

That’s why we built YAHMP, an open-source framework, to study how different modeling and training factors affect tracking performance. We vary the motion command structure and the observation history size. We compare direct and residual action formulation, different actuation profiles, and train with or without random hand forces. We also compare single-stage PPO and teacher–student training.

## 3. Training and evaluation

We retarget around 11 thousands AMASS and OMOMO motion clips to the G1 kinematics, then use them to train a nominal motion tracking policy and seven variants. Each variant changes one design choice while the training motions and reward stay fixed.

*Reveal Evaluation.*

For evaluation, we retained around one thousand motion clips not seen during training and run all eight policies in simulation to track them.
Every policy completes every clip without falling, and we compare tracking errors for the base, key bodies, and joints.

## 4. Motion reference composition

Recent tracking methods not always include reference joint velocities in the motion command. Our nominal policy includes them, and we compare it with a variant that instead leaves them out.

*Reveal the table and point to the No-ref-joint-vel row.*

The observed results clearly show that excluding reference joint velocities degrades tracking across all metrics.

## 5. Observation history

We then analyzed the effects of different observation history length. Our nominal policy uses ten past steps. We test what happens if we remove it or extend it to twenty steps.

*Reveal the table. Follow the two rows.*

Removing history sharply degrades tracking, especially at the base. Going up to twenty steps lowers base errors but raises key-body and joint errors. So History-10 offers a good balance between tracking accuracy and input size.

## 6. Residual actions

Some methods apply actions around a fixed default posture, while others use residual actions around the reference pose. We compare these two formulations.

*Reveal the results.*

Residual actions modestly improve posture tracking, with mixed results for base tracking.

## 7. Single-stage PPO vs. teacher–student training

Some humanoid tracking methods use teacher–student training, so we compare it with single-stage PPO. Our nominal PPO setup uses an asymmetric actor–critic. The actor gets deployable observations, and the critic also gets privileged information.

In teacher–student training, we first train a teacher with PPO and privileged observations. We then freeze the teacher and use it to guide a student that receives only deployable observations.

*Reveal the results.*

Teacher guidance yields only modest tracking gains despite the additional training stage.

## 8. Actuation profile — simulation comparison

Recent tracking methods use different PD gains and action scales. In our nominal, mechanics-based profile, we derive the PD gains from reflected actuator inertia, as in BeyondMimic. These gains give us moderate impedance and overdamping. We then select action scales according to each joint's torque limit.
For the alternative profile, we use higher PD gains and a single action scale for all joints, taking the values from previous humanoid tracking methods.

*Reveal Simulation comparison. Move from the tracking table to the peak torques below.*

The two profiles give comparable tracking accuracy in simulation, but the mechanics-based actuation profile limits torque peaks, particularly in the upper body.

## 9. Actuation profile — real G1 comparison

To compare the profiles on the real G1, we use the same crouch motion for both policies. The mechanics-based profile helps sim-to-real transfer by reducing torque peaks and limiting oscillations.

## 10. Hand-force randomization — training

A policy that tracks well in free space may struggle to sustain contact forces. Inspired by FALCON, we apply random hand forces during training so the policy learns to resist them while tracking the reference.

## 11. Hand-force randomization — arm loading experiment

On the real G1, we then compare policies trained with and without hand-force randomization. Both track the same arm posture while we add weight to the hand.
The policy trained without hand pushes yields significantly more, even for small weights. With hand-force randomization, the trained policy sustained loads of 5 and 6 kilos.

## 12. Hand-force randomization — box lifting demonstration

In the box-lifting demonstration, only the policy trained with random hand forces managed to complete the lift.
This suggests that training with random hand forces improves the robot’s ability to perform forceful interactions.

## 13. Comparison with TWIST2

To compare our method with an alternative baseline, we retrain TWIST2 with its original code and configuration, using the same training motions and budget as YAHMP. We then evaluate both on the same held-out test motions.

TWIST2 tracks key-body position a little more accurately, but on every other metric, nominal YAHMP has substantially lower tracking errors.

## 14. Deployment on the real Unitree G1

*Let the montage play through the continuous tracking sequence and the dancing spin.*

Finally, here are some examples of deploying the nominal policy zero-shot on the real Unitree G1.

Here you can see the sim-to-real transfer, carried out without the need for fine-tuning.

The policy also showed significant robustness to external perturbations and the capacity to adapt to soft ground not seen during training.

In these last clips, the G1 continuously tracks a sequence of reference motions, including walking, crouching, and spinning in-place.

## 15. Conclusions

To conclude, these are the design choices that mattered most in our simulation experiments and tests on the real G1.

Including explicit reference joint velocities and a ten-step history in the observations gave the clearest gains in tracking accuracy.
For the actuation profile, moderate stiffness and overdamping helped limit torque peaks and oscillations while maintaining good tracking accuracy.
Incorporating random hand pushes during training helps the robot sustain external loads and perform forceful interactions.

Thank you for your attention.
