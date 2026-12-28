# Six-element phone lens, f/2.0

- lens: US9678314B2/embodiment-1
- source: US9678314B2
- example: Embodiment 1
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.362
- f_number: 2.0
- half_field_deg: 40.25
- wavelength_um: 0.5876
- reading: AI

## Description

A short wide-angle lens for a phone camera, with six plastic elements and a glass filter in
front of the sensor. All twelve lens surfaces are aspheric. The first element carries most of
the positive power. The last element is strongly curved near its edge, so that light arrives at
the edge of the sensor at an acceptable angle. The whole lens is 3.94 mm long.

Rays near the edge of the field meet the last elements far from the axis, where the aspheres
bend back. A line can cross such a surface more than once. A program has to find the crossing
that the light really reaches, which makes this lens a good test of ray and asphere intersection.

![FIG. 1](../figures/fig-1.png)

![FIG. 4 and 5, the aberrations](../figures/fig-4-5.png)

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = (x²/R) / (1 + sqrt(1 - (k+1) x²/R²)) + A4 x⁴ + ... + A16 x¹⁶, where x is the
  distance from the axis. k is the usual conic constant (0 is a sphere).

## System

- Object at infinity. Half field 40.25 degrees (2ω = 80.5).
- Stop: surface 1, which lies 0.300 behind the vertex of the first lens. The thickness of
  -0.300 is printed that way.
- F-number 2.00, so the entrance pupil diameter is 3.362 / 2.00 = 1.681.
- Image plane at the printed distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3 | air | S1, stop |
| 2 | 1.28504 | 0.512 | 1.5441 / 56.12 | R1, L1, asphere |
| 3 | 18.14742 | 0.03 | air | R2, asphere |
| 4 | 5.92272 | 0.181 | 1.651 / 21.51 | R3, L2, asphere |
| 5 | 2.17454 | 0.326 | air | R4, asphere |
| 6 | -3.82949 | 0.182 | 1.651 / 21.51 | R5, L3, asphere |
| 7 | -4.76347 | 0.036 | air | R6, asphere |
| 8 | 7.25357 | 0.293 | 1.5441 / 56.12 | R7, L4, asphere |
| 9 | 15.80279 | 0.375 | air | R8, asphere |
| 10 | -4.08575 | 0.418 | 1.5352 / 56.12 | R9, L5, asphere |
| 11 | -1.04127 | 0.4 | air | R10, asphere |
| 12 | -2.23728 | 0.266 | 1.5352 / 56.12 | R11, L6, asphere |
| 13 | 2.07929 | 0.4 | air | R12, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | R13, filter |
| 15 | infinity | 0.313 | air | R14 |

Materials are index / Abbe number.

| surface | k | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.29068 | 1.7847E-02 | 3.5337E-02 | -3.2663E-02 | 9.4685E-04 | 5.4841E-02 | 6.4451E-02 | -1.5483E-01 |
| 3 | 0 | 2.3349E-02 | -4.8761E-03 | 5.6790E-02 | 3.6658E-03 | -1.0053E-01 | -1.6407E-01 | 2.7579E-02 |
| 4 | 24.765 | -1.7853E-02 | 6.1522E-02 | 4.9823E-02 | -6.6393E-02 | 2.4507E-02 | 2.5579E-02 | -3.2603E-01 |
| 5 | 0.071042 | 1.5093E-02 | 2.4680E-02 | 1.3370E-01 | 8.4530E-02 | -1.5029E-01 | -2.0686E-01 | 1.1062E+00 |
| 6 | 17.812 | -1.8692E-02 | -1.2079E-01 | -3.7673E-02 | 1.2424E-01 | 2.6983E-01 | 3.0893E-01 | 8.1671E-01 |
| 7 | 24.346 | -5.4790E-03 | -9.2846E-02 | 6.7692E-03 | 1.2583E-01 | 1.6635E-01 | 1.3185E-01 | 8.3821E-02 |
| 8 | 0 | -1.3764E-01 | 3.0334E-02 | 2.4634E-02 | 1.2091E-02 | 2.0163E-02 | 2.0732E-02 | -4.4362E-02 |
| 9 | 0 | -1.2637E-01 | -7.4958E-03 | 1.4838E-02 | 9.3693E-03 | 8.2769E-03 | 2.9685E-03 | -5.6950E-03 |
| 10 | 6.7607 | -5.2487E-02 | -2.8816E-02 | 5.5634E-03 | -1.9302E-02 | -2.6709E-03 | 4.4631E-03 | 4.6781E-03 |
| 11 | -3.4085 | -8.3421E-02 | 4.7625E-02 | -2.5576E-03 | 1.9143E-04 | -1.2632E-03 | -2.5269E-04 | 2.4724E-04 |
| 12 | -0.14203 | -5.1284E-04 | 1.1539E-02 | 3.5187E-04 | -1.8271E-04 | -2.0026E-05 | 3.6214E-07 | 9.4893E-07 |
| 13 | -23.334 | -5.9952E-02 | 1.3586E-02 | -3.3725E-03 | 2.3140E-04 | 1.3517E-05 | 7.4264E-07 | 1.3430E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.362 | mm | 0.0134 | printed | Table 5 |
| f1 | focal length of element 1 in air |  | 2.515 | mm | 0.02 | printed | Table 5 |
| f2 | focal length of element 2 in air |  | -5.381 | mm | 0.043 | printed | Table 5 |
| f3 | focal length of element 3 in air |  | -32.501 | mm | 0.26 | printed | Table 5 |
| f4 | focal length of element 4 in air |  | 24.348 | mm | 0.195 | printed | Table 5 |
| f5 | focal length of element 5 in air |  | 2.492 | mm | 0.02 | printed | Table 5 |
| f6 | focal length of element 6 in air |  | -1.971 | mm | 0.016 | printed | Table 5 |
| ih | image height of the chief ray, magnitude | 40.25 deg | 2.897 | mm | 0.058 | printed | IH, Table 5 |
| dist10 | distortion against small-field height | 40.25 deg | 1.5 | % | 0.3 | plot | FIG. 5, top of the curve |
| dist06 | distortion against small-field height | 24.15 deg (0.6 of the field) | 1.7 | % | 0.2 | plot | FIG. 5 |
| dist04 | distortion against small-field height | 16.10 deg (0.4 of the field) | 0.95 | % | 0.2 | plot | FIG. 5 |

The curve is in `curves/distortion.csv`.

## Printed but not compared

- TTL, LB and the condition values (1) to (5): they follow from the table by adding or dividing.
- FIG. 3, 4 and the field curvature in FIG. 5: not read from the plots yet.

## Notes

- The vertical axis of FIG. 5 has no numbers. It is taken as the fraction of the field angle.
- Distortion is h / (h0 tan(angle) / tan(angle0)) - 1, where h is the height of the chief ray and
  h0 its height at a very small angle0. The image plane is not at the paraxial focus, so this
  differs from f tan(angle) by 0.5%. The curve in FIG. 5 starts flat at zero, as this definition
  does and f tan(angle) does not.
- A second AI compared the numbers with the source and found no mistake.
