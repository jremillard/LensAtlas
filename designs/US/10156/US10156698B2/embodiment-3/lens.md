# Wide-angle lens, 6 elements, 2.833 mm, f/1.86

- lens: US10156698B2/embodiment-3
- source: US10156698B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.833
- f_number: 1.86
- half_field_deg: 66.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens assembly".
It has 6 elements and 2 aspheric surfaces. The focal length is 2.833 mm at f/1.86, with a half field
of 66.5 degrees.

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
- Half field: 66.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.767 | 0.975 | 1.5 / 81.6 | element 1 |
| 2 | 2.247 | 2.65 | air |  |
| 3 | -2.95 | 0.651 | 1.5 / 62.1 | element 2 |
| 4 | 28.246 | 0.715 | 1.9 / 31.3 | element 3 |
| 5 | -5.469 | 0.214 | air |  |
| 6 | infinity | 0.041 | air | stop |
| 7 | 5.498 | 1.85 | 1.64 / 60.2 | element 4 |
| 8 | -2.453 | 0.449 | 1.7 / 30.1 | element 5 |
| 9 | 6.263 | -0.006 | air |  |
| 10 | 5.051 | 1.549 | 1.59 / 60.7 | element 6, asphere |
| 11 | -3.469 | 0.5 | air | asphere |
| 12 | infinity | 0.4 | 1.52 / 54.5 |  |
| 13 | infinity | 3.652 | air |  |
| 14 | infinity | 0.4 | 1.52 / 54.5 |  |
| 15 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -8.537 | 1.16E-03 | 2.67E-04 | -1.06E-04 | 9.95E-06 |
| 11 | -2.332 | -3.89E-03 | 2.69E-04 | -2.03E-05 | 8.35E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.833 | mm | 0.0113 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
