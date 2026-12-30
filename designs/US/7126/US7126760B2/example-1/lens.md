# Zoom lens, 15 elements, 4.627 to 51.524 mm, f/1.668 to 2.83

- lens: US7126760B2/example-1
- source: US7126760B2
- example: Example 1, table 1 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.627 to 51.524
- f_number: 1.668 to 2.83
- half_field_deg: 34.5 to 3.293
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Image stabilizing zoom
lens". It has 15 elements and 6 aspheric surfaces. The focal length is 4.627 to 51.524 mm at f/1.668
to 2.83, with a half field of 34.5 to 3.293 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d22 | d27 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.627 | 1.668 | 34.5 | 1 | 35 | 12.4 | 2 | 2.712505 |
| 2 | 24.027 | 2.433 | 7.059 | 27.555 | 8.445 | 9.341 | 5.059 | 2.712636 |
| 3 | 51.524 | 2.83 | 3.293 | 34 | 2 | 11.388 | 3.012 | 2.712383 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -460.108 | 3 | 1.84665 / 23.8 | element 1 |
| 2 | 64.271 | 8.4 | 1.49699 / 81.6 | element 2 |
| 3 | -172.755 | 0.2 | air |  |
| 4 | 96.854 | 4.8 | 1.806 / 40.7 | element 3 |
| 5 | -724.368 | 0.2 | air |  |
| 6 | 41.47 | 5.7 | 1.83499 / 42.7 | element 4 |
| 7 | 114.513 | d7 | air |  |
| 8 | 114.513 | 1 | 1.83499 / 42.7 | element 5 |
| 9 | 9.51 | 6 | air |  |
| 10 | -25.541 | 1.35 | 1.60602 / 57.4 | element 6, asphere |
| 11 | 25.541 | 1.35 | air | asphere |
| 12 | 28.161 | 4 | 1.84665 / 23.8 | element 7 |
| 13 | -21.343 | 1 | 1.83401 / 37.2 | element 8 |
| 14 | infinity | d14 | air |  |
| 15 | infinity | 2.5 | air | stop |
| 16 | 24.425 | 3.5 | 1.5145 / 63.1 | element 9, asphere |
| 17 | -24.425 | 0.8 | air | asphere |
| 18 | infinity | 1 | 1.80518 / 25.4 | element 10 |
| 19 | 60 | 3.5 | air |  |
| 20 | -23.384 | 1 | 1.6968 / 55.6 | element 11 |
| 21 | 23.384 | 1.6 | 1.84665 / 23.8 | element 12 |
| 22 | infinity | d22 | air |  |
| 23 | 25.658 | 3.5 | 1.49699 / 81.6 | element 13 |
| 24 | -25.658 | 1 | 1.84665 / 23.8 | element 14 |
| 25 | 54.731 | 1 | air |  |
| 26 | 17.728 | 4.5 | 1.60602 / 57.4 | element 15, asphere |
| 27 | -17.728 | d27 | air | asphere |
| 28 | infinity | 20 | 1.58913 / 61.2 | plate |
| 29 | infinity | 3 | 1.51633 / 64.1 | plate |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 2.01718 | 4.00028E-05 | 1.19781E-07 | 6.55685E-10 |
| 11 | 2.01718 | -4.00028E-05 | -1.19781E-07 | -6.55685E-10 |
| 16 | -0.0871014 | -1.42231E-05 | -1.42761E-08 | 0 |
| 17 | -0.0871014 | 1.42231E-05 | 1.42761E-08 | 0 |
| 26 | -1.32903 | -2.6955E-05 | 6.30125E-08 | 0 |
| 27 | -1.32903 | 2.6955E-05 | -6.30125E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.627 | mm | 0.0185 | printed | Example 1, table 1 in text.md |
| f_2 | focal length | position 2 | 24.027 | mm | 0.0961 | printed | Example 1, table 1 in text.md |
| f_3 | focal length | position 3 | 51.524 | mm | 0.206 | printed | Example 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of aspheres names surfaces 23 and 24; the coefficients belong to surfaces 26 and 27, as
  in examples 2, 4 and 5: with them there light on the axis comes together, with the printed numbers
  it misses by millimeters.
- The table was read by an AI from the text of the patent and traced before it was taken.
