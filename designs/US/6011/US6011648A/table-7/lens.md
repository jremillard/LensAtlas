# Zoom lens, 3 elements, 36 to 58.5 mm, f/5.8 to 9.12

- lens: US6011648A/table-7
- source: US6011648A
- example: Table 7, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 58.5
- f_number: 5.8 to 9.12
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Optical system having an optical element made of
resin". It has 3 elements and 4 aspheric surfaces. The focal length is 36 to 58.5 mm at f/5.8 to
9.12. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d7 |
|---|---|---|---|---|---|
| 1 | 36 | 5.8 | not given | 14.798 | 13.692218 |
| 2 | 45.9 | 6.87 | not given | 11.379 | 24.529767 |
| 3 | 58.5 | 9.12 | not given | 8.7 | 38.330583 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.867 | 1.6 | 1.62017 / 24.01 | element 1, asphere |
| 2 | 9.598 | 3.2 | air | asphere |
| 3 | -120.44 | 3.41 | 1.5251 / 56.38 | element 2 |
| 4 | -7.911 | 1.533 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -11.896 | 1 | 1.5251 / 56.38 | element 3, asphere |
| 7 | -130.746 | d7 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -7.8927E-04 | 1.1393E-06 | -1.4705E-07 | -1.089E-10 | 4.7116E-11 | -1.9103E-11 |
| 2 | 0 | -5.5901E-04 | 4.5074E-06 | 4.1561E-08 | -4.7538E-10 | -1.0504E-10 | 0 |
| 6 | 0 | 4.771E-04 | -1.1552E-05 | 4.0407E-07 | -1.4217E-08 | 2.3489E-10 | -1.3333E-12 |
| 7 | 0 | 2.787E-04 | -4.2449E-06 | 3.7276E-10 | 2.0256E-10 | 1.6134E-12 | -1.7528E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Table 7 in text.md |
| f_2 | focal length | position 2 | 45.9 | mm | 0.184 | printed | lens table of Table 7 in text.md |
| f_3 | focal length | position 3 | 58.5 | mm | 0.234 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The list of aspheric terms counts the aspheric surfaces and not the surfaces of the lens: its "r3*
  r4*" and "r5* r6*" are the surfaces 1, 2 and 6, 7. Only so the picture is sharp (5 instead of 209
  micrometers).
- A14 is printed once for two surfaces. It is given to the first of them. It changes the picture by
  less than a micrometer.
