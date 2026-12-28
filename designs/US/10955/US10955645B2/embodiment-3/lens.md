# Camera lens, 10 elements, 8.461 mm, f/2.8

- lens: US10955645B2/embodiment-3
- source: US10955645B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.461
- f_number: 2.8
- half_field_deg: 44.09
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens assembly". It
has 10 elements and 4 aspheric surfaces. The focal length is 8.461 mm at f/2.8, with a half field of
44.09 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.092 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.22 | 0.984 | 1.729 / 54.7 | element 1 |
| 2 | 7.437 | 1.857 | air |  |
| 3 | 8.559 | 1.341 | 1.535 / 55.7 | element 2, asphere |
| 4 | 4.717 | 4.271 | air | asphere |
| 5 | -44.47 | 0.8 | 1.487 / 70.4 | element 3 |
| 6 | -372.407 | 0.5 | air |  |
| 7 | 56.885 | 1.693 | 1.755 / 27.6 | element 4 |
| 8 | -184.991 | 4.035 | air |  |
| 9 | 17.082 | 2.218 | 1.744 / 44.8 | element 5 |
| 10 | -17.082 | 0.8 | 1.64 / 34.5 | element 6 |
| 11 | -284.621 | 0.531 | air |  |
| 12 | infinity | 1.291 | air | stop |
| 13 | 100 | 1.889 | 1.678 / 55.3 | element 7 |
| 14 | -18.468 | 0.507 | air |  |
| 15 | 18.453 | 2.868 | 1.62 / 60.3 | element 8 |
| 16 | -9.282 | 1.616 | 1.755 / 27.6 | element 9 |
| 17 | 16.02 | 0.909 | air |  |
| 18 | 76.559 | 2.032 | 1.535 / 55.7 | element 10, asphere |
| 19 | -19.613 | 2 | air | asphere |
| 20 | infinity | 0.84 | 1.517 / 64.2 |  |
| 21 | infinity | 7 | air |  |
| 22 | infinity | 0.5 | 1.517 / 64.2 |  |
| 23 | infinity | 0.519 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -0.030384 | -5.4565E-05 | -3.3034E-06 | 1.2607E-08 |
| 4 | -0.61329 | 2.0512E-04 | -6.2421E-06 | 1.8682E-07 |
| 18 | 0 | -9.8714E-05 | 4.1953E-06 | -1.2804E-07 |
| 19 | 0 | 3.617E-04 | 6.1424E-06 | -3.5358E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.461 | mm | 0.0338 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
