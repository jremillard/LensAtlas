# Wide-angle lens, 6 elements, 2.817 mm, f/2.1

- lens: US8416510B2/table-4
- source: US8416510B2
- example: Table 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.817
- f_number: 2.1
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Optical Logic Inc. from the patent "Imaging lens". It has 6 elements and 6
aspheric surfaces. The focal length is 2.817 mm at f/2.1, with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.478 | 1 | 1.58913 / 61.2 | element 1 |
| 2 | 5.358 | 1.7018 | air |  |
| 3 | 16.801 | 0.65 | 1.53116 / 56 | element 2, asphere |
| 4 | 2.94 | 2.6074 | air | asphere |
| 5 | -9.328 | 2.0592 | 1.6205 / 45 | element 3, asphere |
| 6 | -8.076 | 1.1813 | air | asphere |
| 7 | infinity | 0 | air | stop |
| 8 | 5.077 | 3.3515 | 1.53116 / 56 | element 4, asphere |
| 9 | -4.618 | 0.1 | air | asphere |
| 10 | 11.615 | 2.52 | 1.6968 / 55.5 | element 5 |
| 11 | -2.786 | 0.55 | 1.80518 / 25.5 | element 6 |
| 12 | 27.544 | 0.8 | air |  |
| 13 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 14 | infinity | 2.6363 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 12.46419 | -8.612551E-04 | 1.542889E-04 | -7.449463E-06 | 1.534822E-07 |
| 4 | 0.07844385 | -1.973235E-03 | -6.021815E-05 | 0 | 0 |
| 5 | 0.3544 | -6.79285E-03 | -1.13084E-04 | 5.58445E-05 | -2.534975E-06 |
| 6 | -0.2899 | -2.2347E-03 | 3.5969E-04 | 1.26432E-05 | 3.39869E-06 |
| 8 | -0.0553 | -9.79391E-05 | 5.1141E-04 | -2.04014E-05 | -2.01681E-06 |
| 9 | 0 | 3.38266E-03 | 3.97359E-04 | -3.57221E-06 | 3.603303E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.817 | mm | 0.0113 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
