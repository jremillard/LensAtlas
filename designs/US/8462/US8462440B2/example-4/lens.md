# Wide-angle lens, 14 elements, 1 mm, f/2.9

- lens: US8462440B2/example-4
- source: US8462440B2
- example: Example 4, in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.9
- half_field_deg: 56.72
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
having the same". It has 14 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.9,
with a half field of 56.72 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.46 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.72 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.589 | 0.14 | 1.59282 / 68.6 | element 1 |
| 2 | 1.836 | 0.63 | air |  |
| 3 | 2.053 | 0.14 | 1.497 / 81.5 | element 2 |
| 4 | 1.444 | 0.85 | air |  |
| 5 | 2.497 | 0.14 | 1.43875 / 94.9 | element 3 |
| 6 | 0.705 | 0.92 | air | asphere |
| 7 | -13.566 | 0.35 | 1.92286 / 18.9 | element 4 |
| 8 | 3.318 | 0.28 | air |  |
| 9 | 4.072 | 0.35 | 1.91082 / 35.3 | element 5 |
| 10 | -19.119 | 0.07 | air |  |
| 11 | 2.58 | 0.14 | 1.801 / 35 | element 6 |
| 12 | 0.919 | 0.44 | 1.72047 / 34.7 | element 7 |
| 13 | -3.91 | 0.05 | air |  |
| 14 | -2.255 | 0.35 | 1.618 / 63.3 | element 8 |
| 15 | 0.748 | 0.36 | 1.65412 / 39.7 | element 9 |
| 16 | -3.186 | 0.55 | air |  |
| 17 | 3.859 | 0.17 | 1.834 / 37.2 | element 10 |
| 18 | 1.185 | 0.01 | air |  |
| 19 | 1.206 | 0.34 | 1.497 / 81.5 | element 11 |
| 20 | -0.617 | 0.14 | 1.834 / 37.2 | element 12 |
| 21 | -66.074 | 0.01 | air |  |
| 22 | 5.536 | 0.36 | 1.497 / 81.5 | element 13 |
| 23 | -0.885 | 0.01 | air |  |
| 24 | -2.103 | 0.19 | 1.71736 / 29.5 | element 14, asphere |
| 25 | -1.534 | 2.84 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.691642 | -4.64563E-02 | -6.07658E-02 | 7.97044E-03 | -6.22218E-02 |
| 24 | 3.01727 | -2.5557E-02 | 7.40902E-03 | -1.58247E-03 | -7.77952E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.84 | mm | 0.021 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
