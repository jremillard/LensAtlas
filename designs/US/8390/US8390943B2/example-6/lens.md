# Camera lens, 8 elements, 18.35 mm, f/2.89

- lens: US8390943B2/example-6
- source: US8390943B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.35
- f_number: 2.89
- half_field_deg: 33.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Optical system, and imaging apparatus
incorporating the same". It has 8 elements and 4 aspheric surfaces. The focal length is 18.35 mm at
f/2.89, with a half field of 33.75 degrees.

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
- Half field: 33.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.46 | 0.95 | 1.53071 / 55.67 | element 1, asphere |
| 2 | 8.762 | 1.4 | air | asphere |
| 3 | 27.091 | 2.48 | 1.834 / 37.16 | element 2 |
| 4 | -27.931 | 0.68 | 1.48749 / 70.23 | element 3 |
| 5 | 100.8 | 1.82 | air |  |
| 6 | infinity | 4.42 | air | stop |
| 7 | -13.489 | 0.82 | 1.84 / 24 | element 4 |
| 8 | 162.565 | 0.59 | air |  |
| 9 | -250.212 | 5.13 | 1.741 / 52.64 | element 5 |
| 10 | -10.79 | 0.51 | air |  |
| 11 | 31.744 | 4.62 | 1.7432 / 49.34 | element 6, asphere |
| 12 | -37.928 | 1.4 | air | asphere |
| 13 | -238.328 | 1 | 1.51633 / 64.14 | element 7 |
| 14 | -55.574 | 1.68 | 1.76182 / 26.52 | element 8 |
| 15 | 68.111 | 13.38 | air |  |
| 16 | infinity | 4.05 | 1.51633 / 64.14 |  |
| 17 | infinity | 2.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 1.159 | 4.56502E-05 | -1.39874E-09 | 2.74264E-11 |
| 2 | 0.273 | 3.93049E-05 | 1.98347E-10 | -2.83272E-10 |
| 11 | -0.01 | -2.82264E-05 | 9.40616E-10 | 2.10448E-09 |
| 12 | 0.382 | -7.58543E-06 | -1.43213E-07 | 3.02164E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.35 | mm | 0.0734 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.75 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
