# Camera lens, 13 elements, 35.83 mm, f/2.72

- lens: US11977323B2/table-7
- source: US11977323B2
- example: TABLE-US-00007 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.83
- f_number: 2.72
- half_field_deg: 31.13
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 13 elements and 2 aspheric surfaces. The focal length is 35.83 mm at
f/2.72, with a half field of 31.13 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number 2.72 (focal length divided by entrance pupil diameter).
- Half field: 31.13 degrees.
- Image: surface 26, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.601 | 1.48 | 1.73122 / 54.5 | element 1 |
| 2 | 19.002 | 2.9 | air |  |
| 3 | 175.708 | 3.22 | 1.90475 / 27.0 | element 2 |
| 4 | -44.186 | 1.84 | air |  |
| 5 | -28.498 | 1.5 | 1.92306 / 20.9 | element 3 |
| 6 | -1621.147 | 2.36 | air |  |
| 7 | 223.118 | 3.72 | 1.95567 / 31.9 | element 4 |
| 8 | -54.278 | 3.89 | air |  |
| 9 | infinity | 3.11 | air | stop |
| 10 | 62.581 | 3.78 | 1.95024 / 32.3 | element 5 |
| 11 | -47.175 | 2.02 | air |  |
| 12 | -215.898 | 2 | 1.73062 / 28.5 | element 6 |
| 13 | 37.088 | 4.73 | air |  |
| 14 | -51.553 | 4.25 | 1.49856 / 81.7 | element 7 |
| 15 | -11.430 | 2 | 1.62687 / 36.3 | element 8 |
| 16 | 178.922 | 0.5 | air |  |
| 17 | 32.576 | 5.94 | 1.49696 / 81.7 | element 9, asphere |
| 18 | -27.819 | 2.55 | 2.00083 / 25.5 | element 10 |
| 19 | -24.108 | 1 | air |  |
| 20 | -36.587 | 2 | 1.92759 / 33.9 | element 11, asphere |
| 21 | -31.471 | 1.38 | air |  |
| 22 | -59.334 | 3.87 | 1.49724 / 81.6 | element 12 |
| 23 | -29.232 | 8.77 | air |  |
| 24 | -21.535 | 1 | 1.57470 / 49.5 | element 13 |
| 25 | -144.181 | 20.797696 | air |  |
| 26 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -1.31063E-05 | 2.43229E-08 | 1.15265E-10 | -4.05893E-13 |
| 20 | 0 | -9.87225E-06 | -5.90682E-09 | -5.30564E-11 | -3.11497E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.83 | mm | 0.143 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.13 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 29.29 for the last distance. There the rays do not meet: they come together
  20.6937 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
