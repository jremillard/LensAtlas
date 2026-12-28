# Miniature camera lens, 7 elements, 7.47 mm, f/2.6

- lens: US9507125B2/example-2
- source: US9507125B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.47
- f_number: 2.6
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 7.47 mm at f/2.6, with a half field of 38.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.712 | 0.48 | 1.543812 / 55.5699 | element 1, asphere |
| 2 | 6.56 | 0.28 | air | asphere |
| 3 | infinity | -0.08 | air | stop |
| 4 | 8.676 | 0.51 | 1.5438 / 55.57 | element 2, asphere |
| 5 | -28.537 | 0.029 | air | asphere |
| 6 | 5.944 | 0.564 | 1.6349 / 23.97 | element 3, asphere |
| 7 | 3.045 | 0.343 | air | asphere |
| 8 | 12.794 | 0.681 | 1.5438 / 55.57 | element 4, asphere |
| 9 | -7.984 | 0.998 | air | asphere |
| 10 | -2.392 | 1.186 | 1.5438 / 55.57 | element 5, asphere |
| 11 | -2.386 | 0.021 | air | asphere |
| 12 | 7.769 | 1.476 | 1.5438 / 55.57 | element 6, asphere |
| 13 | 5.147 | 0.864 | air | asphere |
| 14 | -62.288 | 1.105 | 1.6142 / 25.58 | element 7, asphere |
| 15 | 7.497 | 0.295 | air | asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.802E-03 | -6.602E-04 | -1.594E-04 | 0 | 0 | 0 | 0 |
| 2 | 0 | -7.443E-03 | 4.272E-04 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 4.772E-03 | -8.917E-04 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 2.916E-03 | -1.288E-03 | -1.301E-03 | 4.056E-04 | 0 | 0 | 0 |
| 6 | -29.47 | -7.007E-03 | -4.097E-05 | 1.627E-04 | 1.594E-04 | 0 | 0 | 0 |
| 7 | -6.483 | -1.314E-03 | 1.491E-03 | 1.157E-04 | -4.045E-05 | 2.816E-05 | -3.481E-06 | 0 |
| 8 | 0 | 5.325E-04 | 8.206E-04 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 3.947E-03 | 1.154E-03 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 1.56E-02 | -5.492E-04 | 5.607E-05 | 0 | 0 | 0 | 0 |
| 11 | -1.009 | -4.529E-05 | 1.183E-04 | -1.005E-04 | 0 | 0 | 0 | 0 |
| 12 | 0 | -1.29E-02 | 3.363E-04 | -3.456E-05 | 0 | 0 | 0 | 0 |
| 13 | 0 | -1.005E-02 | 1.892E-04 | -5.343E-06 | -1.581E-07 | 0 | 0 | 0 |
| 14 | 0 | -5.997E-03 | 1.359E-04 | 0 | 0 | 0 | 0 | 0 |
| 15 | 0 | -9.601E-03 | 3.703E-04 | -5.393E-06 | -1.896E-07 | 5.631E-09 | 1.437E-10 | -4.749E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.47 | mm | 0.0299 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.3 deg | 5.99 | mm | 0.12 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
