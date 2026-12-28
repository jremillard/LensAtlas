# Camera lens, 6 elements, 17.84 mm, f/2.89

- lens: US8982482B2/example-5
- source: US8982482B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.84
- f_number: 2.89
- half_field_deg: 34.48
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Wide-angle optical system, and imaging
apparatus incorporating the same". It has 6 elements and 2 aspheric surfaces. The focal length is
17.84 mm at f/2.89, with a half field of 34.48 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.485 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.309 | 1.9 | 1.48749 / 70.23 | element 1 |
| 2 | 9.266 | 2.5 | air |  |
| 3 | 18.485 | 2.28 | 1.834 / 37.16 | element 2 |
| 4 | -21.848 | 0.69 | 1.56732 / 42.82 | element 3 |
| 5 | 50.684 | 1.84 | air |  |
| 6 | infinity | 4.17 | air | stop |
| 7 | -9.91 | 0.82 | 1.75211 / 25.05 | element 4 |
| 8 | 79.086 | 5.03 | 1.72916 / 54.68 | element 5 |
| 9 | -10.577 | 0.13 | air |  |
| 10 | 23.052 | 3.59 | 1.53071 / 55.67 | element 6, asphere |
| 11 | -61.341 | 17.15 | air | asphere |
| 12 | infinity | 4.05 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 1.173 | 9.13316E-06 | 9.23192E-08 | 5.37667E-09 |
| 11 | -30.572 | 6.22828E-05 | -1.61482E-08 | 9.06148E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.84 | mm | 0.0714 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.485 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
