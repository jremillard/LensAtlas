# Wide-angle lens, 12 elements, 1 mm, f/2.6

- lens: US9069154B2/example-3
- source: US9069154B2
- example: Example 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.6
- half_field_deg: 58.51
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM CORPORATION from the patent "Projection lens and projection type
display device". It has 12 elements and 3 aspheric surfaces. The focal length is 1 mm at f/2.6, with
a half field of 58.51 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.505 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.40685 | 0.69838 | 1.491 / 57.58 | element 1, asphere |
| 2 | 4.02062 | 2.35611 | air | asphere |
| 3 | 9.09031 | 0.43949 | 1.70154 / 41.24 | element 2 |
| 4 | 2.57109 | 1.32108 | air |  |
| 5 | -217.54041 | 0.3225 | 1.71299 / 53.87 | element 3 |
| 6 | 2.3158 | 2.24074 | air |  |
| 7 | 5.14893 | 1.08266 | 1.64769 / 33.79 | element 4 |
| 8 | -46.72931 | 0.72994 | air |  |
| 9 | 3.32718 | 0.59924 | 1.51742 / 52.43 | element 5 |
| 10 | -6.22396 | 0.75385 | air |  |
| 11 | infinity | -0.21063 | air | stop |
| 12 | -3.27422 | 0.45675 | 1.83481 / 42.73 | element 6 |
| 13 | 5.68331 | 0.01442 | air |  |
| 14 | 2.79808 | 0.94086 | 1.68893 / 31.07 | element 7 |
| 15 | -2.93453 | 0.01441 | air |  |
| 16 | -7.98237 | 0.02162 | 1.525 / 53 | element 8, asphere |
| 17 | -4.75878 | 0.23043 | 1.51633 / 64.14 | element 9 |
| 18 | -2.81917 | 0.01443 | air |  |
| 19 | -4.6734 | 0.4302 | 1.48749 / 70.23 | element 10 |
| 20 | -1.59966 | 0.01442 | air |  |
| 21 | -1.92149 | 0.17297 | 1.80518 / 25.42 | element 11 |
| 22 | 2.78255 | 0.94834 | 1.497 / 81.54 | element 12 |
| 23 | -1.98237 | 2.67233 | air |  |
| 24 | infinity | 0.15135 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.16071 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.4334836 | 1.031037E-03 | 2.0003838E-03 | -2.0740629E-05 | -6.9900363E-05 | 3.5161937E-07 | 2.2232769E-06 | -5.1978151E-08 |
| 2 | -0.83980283 | 9.2934761E-04 | 1.5776029E-03 | 4.4658004E-06 | -5.995005E-05 | 2.0900846E-07 | -5.3415354E-06 | 2.4204738E-08 |
| 16 | -8.1878967 | -8.2146326E-03 | -4.1941707E-02 | -6.4085479E-02 | 5.7503734E-02 | -1.7277512E-02 | -3.594154E-02 | -4.226056E-03 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.4134423E-08 | -2.2605146E-08 | 2.3284958E-09 | 5.1233179E-11 | -1.5472435E-10 | 4.5874587E-11 | -3.8050398E-12 |
| 2 | 1.3608183E-07 | 9.2563205E-09 | -1.1734975E-09 | -2.7159832E-11 | -5.059078E-11 | -9.2891584E-12 | 3.347386E-12 |
| 16 | 3.7596886E-02 | -5.0033081E-03 | -1.2043889E-02 | -3.7172159E-03 | 5.20473E-03 | 8.9618892E-03 | -1.0653366E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
