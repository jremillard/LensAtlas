# Zoom lens, 9 elements, 5.15 to 24.11 mm, f/3.72 to 6.16

- lens: US8253845B2/example-1
- source: US8253845B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 24.11
- f_number: 3.72 to 6.16
- half_field_deg: 41.5 to 9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Zoom lens and imaging apparatus". It has 9
elements and 2 aspheric surfaces. The focal length is 5.15 to 24.11 mm at f/3.72 to 6.16, with a
half field of 41.5 to 9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 3.72 | 41.5 | 0.3 | 9.023 | 3.942 | 3.427 |
| 2 | 11.14 | 4.46 | 19.25 | 4.831 | 2.503 | 3.338 | 6.91 |
| 3 | 24.11 | 6.16 | 9 | 9.943 | 0.601 | 12.658 | 3.909 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.0877 | 0.63 | 1.94595 / 17.98 | element 1 |
| 2 | 14.943 | 2.35 | 1.83481 / 42.71 | element 2 |
| 3 | infinity | d3 | air |  |
| 4 | 292.8689 | 0.54 | 1.90366 / 31.32 | element 3 |
| 5 | 4.82 | 1.68 | air |  |
| 6 | infinity | 0.51 | 1.834 / 37.16 | element 4 |
| 7 | 8.7482 | 0.2 | air |  |
| 8 | 7.0431 | 2 | 1.94595 / 17.98 | element 5 |
| 9 | 41.8545 | d9 | air |  |
| 10 | infinity | 0.8 | air | stop |
| 11 | 3.843 | 3.01 | 1.60311 / 60.64 | element 6 |
| 12 | -16.036 | 0.59 | 1.92286 / 18.9 | element 7 |
| 13 | infinity | 0.2 | air |  |
| 14 | 5.7045 | 0.89 | 1.60596 / 26.92 | element 8, asphere |
| 15 | 3.4351 | d15 | air | asphere |
| 16 | 11.5943 | 1.82 | 1.58913 / 61.14 | element 9 |
| 17 | infinity | d17 | air | added in the patent |
| 18 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 19 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 14 | -2.48309896 | 3.58815557E-03 | -1.86523615E-02 | 1.57809864E-02 | -1.20833516E-02 | 2.00848774E-03 | 2.24549843E-03 | -1.45484897E-03 |
| 15 | -2.24024416 | 3.60195185E-03 | -1.13481606E-02 | 1.79315959E-02 | -1.5281759E-02 | 4.66269367E-03 | 9.87875708E-04 | -1.05009095E-03 |

| surface | A10 |
|---|---|
| 14 | 2.63150745E-04 |
| 15 | 2.12482748E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.14 | mm | 0.0446 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 24.11 | mm | 0.0964 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: number of surfaces.
- The radius of surface 17 (rear face of the last lens) is not printed. It is taken as flat, which
  reproduces the printed focal lengths and puts the paraxial focus directly behind the 0.8 mm plate.
