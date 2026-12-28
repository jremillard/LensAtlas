# Wide-angle lens, 11 elements, 4.109 mm, f/1.8

- lens: US9638891B2/example-2
- source: US9638891B2
- example: Example 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.109
- f_number: 1.8
- half_field_deg: 49.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements with spherical surfaces only. The focal length is 4.109 mm at f/1.8, with a half
field of 49.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.74666 | 2.853 | 1.51633 / 64.14 | element 1 |
| 2 | 70.46242 | 0.1 | air |  |
| 3 | 16.07143 | 1 | 1.71299 / 53.87 | element 2 |
| 4 | 5.94874 | 3.345 | air |  |
| 5 | -166.01716 | 0.8 | 1.72916 / 54.68 | element 3 |
| 6 | 7.06402 | 1.892 | air |  |
| 7 | -42.82667 | 4.458 | 1.69591 / 30.3 | element 4 |
| 8 | -23.9536 | 0.1 | air |  |
| 9 | 19.83341 | 3.466 | 1.77 / 32.35 | element 5 |
| 10 | 9.65748 | 0.932 | air |  |
| 11 | 12.65846 | 4.005 | 1.76867 / 39.25 | element 6 |
| 12 | -29.88593 | 2.871 | air |  |
| 13 | infinity | 2.093 | air | stop |
| 14 | -69.66553 | 3.649 | 1.78931 / 46.97 | element 7 |
| 15 | -14.02684 | 0.1 | air |  |
| 16 | 30.18083 | 2.602 | 1.497 / 81.54 | element 8 |
| 17 | -8.61514 | 1.01 | 1.87104 / 24.01 | element 9 |
| 18 | -21.03579 | 0.1 | air |  |
| 19 | 14.0552 | 1.117 | 1.73206 / 35 | element 10 |
| 20 | 7.12848 | 2.857 | 1.618 / 63.33 | element 11 |
| 21 | -249.4282 | 5 | air |  |
| 22 | infinity | 0.9 | 1.51633 / 64.14 |  |
| 23 | infinity | 2.426 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.109 | mm | 0.0164 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
