# Miniature camera lens, 5 elements, 4.24 mm

- lens: US8411374B2/example-5
- source: US8411374B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.24
- f_number: 2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length
is 4.24 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.36 | air | stop |
| 2 | 1.814 | 0.69 | 1.53368 / 55.9 | element 1, asphere |
| 3 | -9.246 | 0.05 | air | asphere |
| 4 | 6.139 | 0.34 | 1.6142 / 25.59 | element 2, asphere |
| 5 | 1.643 | 0.45 | air | asphere |
| 6 | 14.601 | 0.52 | 1.53368 / 55.9 | element 3, asphere |
| 7 | -4.505 | 0.26 | air | asphere |
| 8 | -1.498 | 0.61 | 1.53368 / 55.9 | element 4, asphere |
| 9 | -1.027 | 0.42 | air | asphere |
| 10 | 12.18 | 0.45 | 1.53368 / 55.9 | element 5, asphere |
| 11 | 1.488 | 0.46 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.69 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.603 | 1.92984E-02 | -2.20073E-03 | 8.5745E-03 | 0 | 0 |
| 3 | -507.451 | -9.62241E-03 | 5.3884E-02 | -2.94817E-02 | 0 | 0 |
| 4 | -51.117 | -4.13389E-02 | 7.14397E-02 | -4.29244E-02 | -3.84809E-03 | 0 |
| 5 | -0.346 | -1.19863E-01 | 1.38921E-01 | -8.27229E-02 | 2.36909E-02 | 0 |
| 6 | -535.957 | -2.51071E-02 | -2.95193E-02 | 1.21599E-02 | 8.81144E-03 | 0 |
| 7 | -14.791 | -6.30609E-02 | 5.7098E-02 | -4.46778E-02 | 1.64181E-02 | 0 |
| 8 | -0.207 | 1.87684E-02 | 1.11253E-01 | -4.98797E-02 | 1.2331E-02 | -1.16581E-03 |
| 9 | -1.825 | 9.02884E-03 | -1.05024E-02 | 1.85446E-02 | -3.78854E-03 | -9.42612E-05 |
| 10 | -949.972 | -5.43092E-02 | 1.16749E-03 | 8.41177E-04 | 2.60846E-04 | -4.79714E-05 |
| 11 | -8.476 | -5.61138E-02 | 1.25647E-02 | -3.12325E-03 | 4.29571E-04 | -2.63925E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.017 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
