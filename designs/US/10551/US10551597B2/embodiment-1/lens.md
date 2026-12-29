# Camera lens, 6 elements, 5.91 mm, f/1.64

- lens: US10551597B2/embodiment-1
- source: US10551597B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.91
- f_number: 1.64
- half_field_deg: 31.212
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Telephoto lens assembly". It
has 6 elements and 2 aspheric surfaces. The focal length is 5.91 mm at f/1.64.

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
- Half field: 31.212 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.58 | 0.945 | 1.52 / 65 | element 1 |
| 2 | 3.39 | 4.005 | air |  |
| 3 | -3.61 | 1.88 | 1.9 / 35 | element 2 |
| 4 | -4.9 | 0.1 | air |  |
| 5 | infinity | 0.085 | air | stop |
| 6 | 12.41 | 1.646 | 1.52 / 80 | element 3 |
| 7 | -9.71 | 1.082 | air |  |
| 8 | 5.89 | 2.453 | 1.78 / 50 | element 4 |
| 9 | 10.46 | 0.419 | 1.94 / 18 | element 5 |
| 10 | 4.17 | 0.734 | air |  |
| 11 | 6.33 | 2.832 | 1.68 / 54 | element 6, asphere |
| 12 | -46.94 | 3.368 | air | asphere |
| 13 | infinity | 0.8 | 1.52 / 54.5 |  |
| 14 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.215 | -4.01E-04 | -2E-05 | -1.22E-05 | 2.982E-07 |
| 12 | -170 | 1.892E-06 | -1.04E-04 | -2.94E-06 | -2.23E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.91 | mm | 0.0236 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
