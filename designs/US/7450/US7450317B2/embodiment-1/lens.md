# Zoom lens, 6 elements

- lens: US7450317B2/embodiment-1
- source: US7450317B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens". It has 6 elements and 8
aspheric surfaces. The patent prints no focal length; the table gives 5.029 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.804 | 0.848 | 1.625 / 59.31 | element 1, asphere |
| 2 | 3.732 | 1.298 | air | asphere |
| 3 | 4.29 | 1.293 | 1.755 / 27.66 | element 2, asphere |
| 4 | 5.348 | 7.199 | air | asphere |
| 5 | 2.882 | 1.504 | 1.625 / 59.31 | element 3, stop |
| 6 | -11.442 | 0.362 | air |  |
| 7 | -3.659 | 0.8 | 1.755 / 27.66 | element 4, asphere |
| 8 | -13.386 | 0.5 | air | asphere |
| 9 | 24.753 | 2.173 | 1.53 / 55.8 | element 5, asphere |
| 10 | infinity | 2.229 | 1.53 / 55.8 | element 6 |
| 11 | 88.626 | 2.571 | air | asphere |
| 12 | infinity | 0.52 | 1.516 / 64.14 |  |
| 13 | infinity | 1.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 4.27646E-03 | -1.6197E-04 | -1.04706E-05 | 8.48132E-07 | -1.61769E-08 |
| 2 | 0 | 7.7841E-04 | 8.7659E-04 | -7.08153E-06 | -1.30187E-05 | 6.67016E-07 |
| 3 | 0 | -7.44448E-03 | 9.07077E-04 | -2.58852E-05 | -3.20149E-06 | 1.08725E-07 |
| 4 | 0 | -7.37076E-03 | 8.81571E-04 | -5.34411E-05 | -6.07481E-07 | 3.95697E-08 |
| 7 | 0 | 2.24737E-02 | -3.14643E-03 | 1.50939E-03 | -5.87088E-04 | 8.03848E-05 |
| 8 | 3.355488 | 2.7011E-02 | -5.08616E-04 | 1.25927E-03 | -4.35923E-04 | 8.03387E-05 |
| 9 | 0 | 4.48534E-04 | -3.5604E-05 | 2.4904E-06 | -1.91488E-07 | 0 |
| 11 | 0 | 1.24689E-03 | -3.02562E-05 | -2.99056E-06 | 1.37899E-07 | 1.70754E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1.05 | mm | 0.1 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 5.029 mm follows from the table.
