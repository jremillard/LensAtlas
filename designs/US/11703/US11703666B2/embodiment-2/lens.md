# Camera lens, 6 elements, 5.335 mm

- lens: US11703666B2/embodiment-2
- source: US11703666B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.335
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by TAMRON CO., LTD. from the patent "Imaging lens and imaging device". It has 6
elements and 4 aspheric surfaces. The focal length is 5.335 mm.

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
| 1 | 7.78 | 1 | 1.8411 / 40.04 | element 1, asphere |
| 2 | 2.943 | 2.333 | air | asphere |
| 3 | -21.774 | 4.93 | 1.8081 / 22.76 | element 2 |
| 4 | -11.651 | 0.608 | air |  |
| 5 | infinity | 2.848 | air | stop |
| 6 | 22.292 | 3.16 | 1.592 / 67.02 | element 3, asphere |
| 7 | -7.88 | 0.15 | air | asphere |
| 8 | 33.098 | 3.25 | 1.603 / 65.46 | element 4 |
| 9 | -8 | 0.7 | 1.7618 / 26.61 | element 5 |
| 10 | 26.023 | 0.15 | air |  |
| 11 | 19.336 | 2.65 | 1.618 / 63.41 | element 6 |
| 12 | -26.047 | 1 | air |  |
| 13 | infinity | 0.9 | 1.5163 / 64.15 |  |
| 14 | infinity | 6.321 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.5057 | -5.6702E-03 | 3.103E-04 | -1.0347E-05 | 1.5386E-07 |
| 2 | -2.7781 | 2.6087E-03 | -1.6268E-04 | 2.1555E-05 | -7.3796E-07 |
| 6 | 0 | -9.8803E-05 | -3.2297E-06 | 1.9857E-07 | 8.7236E-09 |
| 7 | 0 | 2.6671E-04 | -6.0984E-06 | 4.9488E-07 | -1.3612E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.3345 | mm | 0.0213 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
