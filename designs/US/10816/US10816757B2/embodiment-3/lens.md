# Camera lens, 5 elements, 4.86 mm

- lens: US10816757B2/embodiment-3
- source: US10816757B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.86
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 2 aspheric surfaces. The focal length is 4.86 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.25290317 | 0.6 | 1.66672 / 48.4005 | element 1, conic |
| 2 | 3.288228207 | 2.73 | air | conic |
| 3 | 6.911075634 | 1.844 | 1.788 / 47.4726 | element 2, conic |
| 4 | -26.33326815 | -0.05 | air | conic |
| 5 | infinity | 2.993 | air | stop |
| 6 | -7.963433956 | 0.913 | 1.5112 / 56.7745 | element 3, asphere |
| 7 | -3.833597762 | 0.05 | air | asphere |
| 8 | 5.973103164 | 4.3 | 1.66672 / 48.4005 | element 4, conic |
| 9 | -3.3986229 | 0.002 | air | conic |
| 10 | -3.3986229 | 0.805 | 1.92285 / 18.8915 | element 5, conic |
| 11 | 11.9047619 | 0.6 | air | conic |
| 12 | infinity | 0.61 | 1.517 / 23.89 |  |
| 13 | infinity | 0.773 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | -1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | -1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | -1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | -9.543304 | -2.236423E-03 | -1.821251E-03 | 9.915869E-04 | -2.513134E-04 | 1.591844E-05 | 2.579094E-06 | -3.361716E-07 |
| 7 | -1.1571941 | 2.502012E-03 | -2.178397E-03 | 1.104085E-03 | -2.795099E-04 | 3.045933E-05 | -8.023697E-07 | -6.363948E-08 |
| 8 | -1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | -1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | -1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | -1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.8596 | mm | 0.0194 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.49204 | mm | 0.0599 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.0944 | mm | 0.0568 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.4089 | mm | 0.107 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.96639 | mm | 0.0317 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.76783 | mm | 0.0221 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element5` (calculated -2.79433). The patent means something else, or the number was misread.
