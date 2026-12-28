# Wide-angle lens, 7 elements, 1.62 mm, f/1.8

- lens: US11415775B2/embodiment-1
- source: US11415775B2
- example: Embodiment 1, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.62
- f_number: 1.8
- half_field_deg: 106.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI LIANCHUANG ELECTRONIC CO., LTD. from the patent "Ultra-wide-angle lens
including six lenses of --++-+ refractive powers, or seven lenses of --++-++ or ---+-++ refractive
powers". It has 7 elements and 4 aspheric surfaces. The focal length is 1.62 mm at f/1.8, with a
half field of 106.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 106.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.476266 | 1.004595 | 1.804 / 46.59 | element 1 |
| 2 | 4.376092 | 2.790159 | air |  |
| 3 | 29.146981 | 0.543682 | 1.589 / 61.25 | element 2, asphere |
| 4 | 4.183646 | 1.567953 | air | asphere |
| 5 | 26.082369 | 0.500312 | 1.755 / 52.34 | element 3 |
| 6 | 4.198447 | 0.68403 | air |  |
| 7 | 8.2129 | 2.129112 | 1.923 / 20.88 | element 4 |
| 8 | -8.2129 | 0.633344 | air |  |
| 9 | infinity | 1.535645 | air | stop in the patent, stop |
| 10 | -28.458624 | 0.502904 | 1.946 / 17.98 | 9 in the patent, element 5 |
| 11 | 4.955436 | 3.082691 | 1.691 / 54.86 | 10 in the patent, element 6 |
| 12 | -4.955436 | 0.095714 | air | 11 in the patent |
| 13 | 5.596978 | 3.098848 | 1.554 / 71.72 | 12 in the patent, element 7, asphere |
| 14 | -11.364539 | 2.3 | air | 13 in the patent, asphere |
| 15 | infinity | 0.8 | 1.517 / 64.21 | 14 in the patent |
| 16 | infinity | 0.731935 | air | 15 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 30.484932 | 6.27481E-03 | -4.257815E-04 | 5.344742E-06 | 5.59371E-08 |
| 4 | 0.798868 | 7.274487E-03 | -9.849226E-05 | -3.069595E-05 | -7.350995E-06 |
| 13 | -1.134628 | -9.152092E-04 | 1.137297E-04 | -1.069101E-05 | 3.329655E-07 |
| 14 | -4.818635 | -9.868806E-04 | 1.428615E-04 | -1.390002E-05 | 4.432497E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.62 | mm | 0.00648 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
