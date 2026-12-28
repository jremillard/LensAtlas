# Zoom lens, 14 elements, 7.3 to 48.7 mm, f/2.9 to 4.8

- lens: US7199940B2/example-4
- source: US7199940B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.3 to 48.7
- f_number: 2.9 to 4.8
- half_field_deg: 38.4 to 6.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 14 elements and 2
aspheric surfaces. The focal length is 7.3 to 48.7 mm at f/2.9 to 4.8, with a half field of 38.4 to
6.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d23 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.3 | 2.9 | 38.4 | 1.8 | 24.6785 | 3.3239 | 6.3759 | 2.6222 | 1.000032 |
| 2 | 24 | 3.9 | 12.85 | 17.8458 | 8.2615 | 1.5579 | 15.2556 | 5.0974 | 1.000468 |
| 3 | 48.7 | 4.8 | 6.4 | 25.5276 | 3.2 | 1.5 | 24.6538 | 4.1067 | 1.001002 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.0839 | 1.2 | 1.85026 / 32.35 | element 1 |
| 2 | 31.9927 | 8.25 | 1.49782 / 82.52 | element 2 |
| 3 | 229.0922 | 0.1 | air |  |
| 4 | 32.5008 | 5.5 | 1.62041 / 60.29 | element 3 |
| 5 | 180.758 | d5 | air |  |
| 6 | 348.6512 | 2.25 | 1.79668 / 45.37 | element 4 |
| 7 | 8.4204 | 6.76 | air | asphere |
| 8 | -22.6529 | 0.9 | 1.51633 / 64.14 | element 5 |
| 9 | 13.9142 | 0.3 | air |  |
| 10 | 14.8081 | 3.2 | 1.84666 / 23.78 | element 6 |
| 11 | 137.4384 | d11 | air |  |
| 12 | 35.9124 | 0.9 | 1.801 / 34.96 | element 7 |
| 13 | 18.8088 | 2.5 | 1.49782 / 82.52 | element 8 |
| 14 | -31.7991 | 1.2 | air |  |
| 15 | infinity | 1.2 | air | stop |
| 16 | 10.444 | 3.6 | 1.60562 / 43.73 | element 9 |
| 17 | -10.6282 | 1.8 | 1.72342 / 37.95 | element 10 |
| 18 | 15.3008 | d18 | air |  |
| 19 | 40.4812 | 2.85 | 1.79668 / 45.37 | element 11, asphere |
| 20 | -12.7297 | 0.2 | air |  |
| 21 | -37.4296 | 3 | 1.49782 / 82.52 | element 12 |
| 22 | -8.154 | 1 | 1.801 / 34.96 | element 13 |
| 23 | 63.958 | d23 | air |  |
| 24 | 19.8524 | 2.6 | 1.51633 / 64.14 | element 14 |
| 25 | 1344.6027 | d25 | air |  |
| 26 | infinity | 2.76 | 1.5168 / 64.2 |  |
| 27 | infinity | 1.441 | air |  |
| 28 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.3 | 1.0988E-06 | -7.2334E-07 | 1.1607E-08 | -1.247E-10 |
| 19 | 0 | -1.0498E-04 | -4.3631E-07 | 1.7227E-08 | -4.441E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 48.7 | mm | 0.195 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
