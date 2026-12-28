# Zoom lens, 14 elements, 22.7 to 67.9 mm, f/2.92

- lens: US11079577B2/example-1
- source: US11079577B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.7 to 67.9
- f_number: 2.92
- half_field_deg: 45.55 to 16.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 14 elements and 3
aspheric surfaces. The focal length is 22.7 to 67.9 mm at f/2.92, with a half field of 45.55 to
16.82 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d11 | d17 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.7 | 2.92 | 45.55 | 63.985 | 1 | 1.9 | 20.431 | 8.701 | 7.699 | 11.754998 |
| 2 | 50 | 2.92 | 22.84 | 10.998 | 1.763 | 12.973 | 12.752 | 16.48 | 9.815 | 20.188188 |
| 3 | 67.9 | 2.92 | 16.82 | 3.1 | 1 | 26.707 | 12.052 | 16.78 | 6.069 | 25.262706 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 270 | 2.9 | 1.74389 / 49.53 | element 1 |
| 2 | 33.2562 | 13.215 | air | asphere |
| 3 | -1900.2102 | 2.1 | 1.59349 / 67 | element 2 |
| 4 | 35.8236 | 7.7 | 2.001 / 29.12 | element 3 |
| 5 | 79.6938 | d5 | air |  |
| 6 | 271.3181 | 7.4 | 1.83481 / 42.73 | element 4 |
| 7 | -36.9149 | 1.5 | 1.7552 / 27.57 | element 5 |
| 8 | -164 | d8 | air |  |
| 9 | 39.7511 | 1.5 | 1.85 / 27.03 | element 6 |
| 10 | 25.6246 | 10.8 | 1.59319 / 67.9 | element 7 |
| 11 | -134.6401 | d11 | air |  |
| 12 | infinity | 2.35 | air | stop |
| 13 | -65.9523 | 1.3 | 1.801 / 34.92 | element 8 |
| 14 | 18.5797 | 4.7 | 1.90366 / 31.27 | element 9 |
| 15 | 51.6074 | 0.919 | air |  |
| 16 | 45.9293 | 2.5 | 1.94595 / 17.98 | element 10 |
| 17 | 120 | d17 | air |  |
| 18 | 47.535 | 7.1 | 1.48749 / 70.31 | element 11 |
| 19 | -24.2409 | 1.3 | 1.69895 / 30.13 | element 12 |
| 20 | -74.7188 | d20 | air |  |
| 21 | 113 | 4.2 | 1.58913 / 61.15 | element 13 |
| 22 | -108 | d22 | air | asphere |
| 23 | -30.5616 | 1.5 | 1.58913 / 61.15 | element 14, asphere |
| 24 | -81.9388 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1 | 2.97162E-06 | 1.6251E-09 | 2.42658E-13 | 4.56491E-16 | 8.0265E-19 |
| 22 | 0 | 8.43912E-06 | 6.6889E-10 | 1.69267E-11 | -5.36609E-14 | 0 |
| 23 | 0 | 8.13845E-06 | -4.05875E-09 | 1.66491E-11 | -5.84964E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.7 | mm | 0.0908 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.75 | mm | 0.047 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.55 deg, position 1 | 19.32 | mm | 0.386 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.19 | mm | 0.0808 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 25.26 | mm | 0.101 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
