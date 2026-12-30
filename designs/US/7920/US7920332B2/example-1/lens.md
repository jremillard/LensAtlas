# Zoom lens, 9 elements, 1 to 6.59 mm, f/3.52 to 6.35

- lens: US7920332B2/example-1
- source: US7920332B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 6.59
- f_number: 3.52 to 6.35
- half_field_deg: 37.07 to 6.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Variable-focal-length lens system and imaging
apparatus". It has 9 elements and 6 aspheric surfaces. The focal length is 1 to 6.59 mm at f/3.52 to
6.35, with a half field of 37.07 to 6.32 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d12 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 3.52 | 37.07 | 0.078 | 2.082 | 0.691 | 0.979 | 0.29 | 0.273503 |
| 2 | 3.12 | 5.55 | 13.37 | 1.275 | 0.882 | 1.041 | 2.092 | 0.026 | 0.274344 |
| 3 | 6.59 | 6.35 | 6.315 | 2.204 | 0.291 | 1.432 | 2.263 | 0.056 | 0.27015 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.3019 | 0.117 | 1.92286 / 20.8 | element 1 |
| 2 | 1.9925 | 0.702 | 1.835 / 42.98 | element 2 |
| 3 | 13.2532 | d3 | air |  |
| 4 | 12.652 | 0.126 | 1.883 / 40.8 | element 3, asphere |
| 5 | 1.1873 | 0.402 | air | asphere |
| 6 | -5.1283 | 0.087 | 1.72317 / 53.86 | element 4 |
| 7 | 1.7476 | 0.106 | air |  |
| 8 | 1.5905 | 0.191 | 1.94595 / 17.98 | element 5 |
| 9 | 2.8885 | d9 | air |  |
| 10 | infinity | 0.194 | air | stop |
| 11 | 1.5651 | 0.431 | 1.59201 / 67.05 | element 6, asphere |
| 12 | -1.8863 | d12 | air | asphere |
| 13 | -5.9528 | 0.313 | 1.88515 / 39.5 | element 7 |
| 14 | -0.6803 | 0.107 | 1.7552 / 27.53 | element 8 |
| 15 | 2.5339 | d15 | air | asphere |
| 16 | 9.4104 | 0.348 | 1.618 / 63.39 | element 9, asphere |
| 17 | -2.2171 | d17 | air |  |
| 18 | infinity | 0.181 | 1.51633 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 1.50416E-01 | -4.75468E-02 |
| 5 | 0.9046 | 1.46891E-01 | 5.02663E-02 |
| 11 | -1.1038 | -8.26855E-02 | -4.3873E-02 |
| 12 | 0 | -2.30199E-02 | 0 |
| 15 | 0 | 2.25214E-01 | 6.65918E-02 |
| 16 | 0 | -1.58512E-02 | 3.20069E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.274 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 3.12 | mm | 0.0125 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.274 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 6.59 | mm | 0.0264 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.274 | mm | 0.006 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
