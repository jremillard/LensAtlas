# Miniature camera lens, 6 elements, 4.178 mm, f/1.9

- lens: US10775590B2/embodiment-1
- source: US10775590B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.178
- f_number: 1.9
- half_field_deg: 40.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.178 mm at f/1.9, with a half field of
40.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.287 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.048 | 0.302 | 1.4693 / 38 | element 1, asphere |
| 2 | 2.599 | 0.044 | air | asphere |
| 3 | 3.297 | 0.442 | 1.7254 / 55.9 | element 2, asphere |
| 4 | 13.454 | 0.048 | air | asphere |
| 5 | 4.979 | 0.531 | 2.0622 / 23.5 | element 3, asphere |
| 6 | 2.681 | 0.21 | air | asphere |
| 7 | 8.007 | 0.491 | 1.5896 / 55.8 | element 4, asphere |
| 8 | -7.282 | 0.411 | air | asphere |
| 9 | -3.61 | 0.333 | 1.6431 / 21.4 | element 5, asphere |
| 10 | -7.919 | 0.247 | air | asphere |
| 11 | 1.122 | 0.865 | 1.4839 / 55.7 | element 6, asphere |
| 12 | 1.05 | 0.609 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.611 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.16038 | 4.484546E-03 | 4.982746E-03 | -1.7510993E-02 | 1.1639438E-02 | -8.656395E-03 | 3.601218E-03 | -1.69E-03 |
| 2 | 2.1487 | -3.6960961E-02 | -5.9103485E-02 | 4.5428214E-02 | 9.518569E-03 | -1.2886621E-02 | 2.276203E-03 | -2.25724E-03 |
| 3 | 0.70832 | 8.402253E-03 | -3.7200088E-02 | 1.259001E-03 | 3.9965322E-02 | -2.3894381E-02 | -4.30939E-05 | 2.591397E-03 |
| 4 | -19.61 | -1.0291852E-02 | 2.2015947E-02 | -1.283294E-01 | 7.4750574E-02 | 1.6055352E-02 | -1.3929935E-02 | 1.538762E-03 |
| 5 | 13.97 | -8.2006642E-02 | 1.106722E-03 | -4.3824034E-02 | -3.2721162E-02 | 9.0189111E-02 | -3.0673901E-02 | -1.904271E-03 |
| 6 | -4.9642 | -1.0974345E-02 | 2.5970843E-02 | -1.378094E-01 | 2.0073979E-01 | -1.2629022E-01 | 3.4507977E-02 | -2.794968E-03 |
| 7 | 35.262 | -1.207044E-02 | -2.1197834E-02 | 6.9084953E-02 | -5.7699733E-02 | 3.56113E-05 | 2.74E-02 | -1.18E-02 |
| 8 | 24.231 | -2.4776789E-02 | -6.9109162E-02 | 1.3161033E-01 | -9.5670415E-02 | 4.2229208E-02 | -7.08E-03 | -1.6E-04 |
| 9 | -64.08 | 1.1838219E-01 | -2.8704065E-01 | 3.9159464E-01 | -4.3898494E-01 | 3.05E-01 | -1.16E-01 | 1.81E-02 |
| 10 | -359.24 | -8.8665496E-02 | 2.0232308E-01 | -2.6389941E-01 | 1.75E-01 | -6.5E-02 | 1.27E-02 | -1E-03 |
| 11 | -6.925 | -8.8665496E-02 | 2.8978918E-02 | -3.522646E-03 | 3.18121E-05 | 4.51707E-05 | 2.64E-06 | -9.63E-07 |
| 12 | -5.0813 | -1.2798799E-01 | 1.684142E-02 | -2.720052E-03 | 1.84E-04 | 3.14E-06 | -7.17E-07 | -2.74E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.178 | mm | 0.0167 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.088665496), so one of the two was probably copied by mistake. With the printed numbers rays
  off the axis do not meet in a sharp point. The other lenses of this applicant from the same time
  have the same fault. The number is as printed.
