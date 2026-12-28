# Camera lens, 13 elements, 51.51 mm, f/2.85

- lens: US9632289B2/example-4
- source: US9632289B2
- example: Example 4, TABLE-US-00013 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.51
- f_number: 2.85
- half_field_deg: 15.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Macro lens system and imaging apparatus". It
has 13 elements and 2 aspheric surfaces. The focal length is 51.51 mm at f/2.85, with a half field
of 15.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3572.1034 | 1.25 | 1.92286 / 18.9 | element 1 |
| 2 | 31.1032 | 5.53 | 1.59522 / 67.74 | element 2 |
| 3 | -61.9607 | 0.1 | air |  |
| 4 | 27.163 | 4.23 | 1.80348 / 40.44 | element 3, asphere |
| 5 | -151.2957 | 1.6 | air |  |
| 6 | -77.4745 | 1.1 | 1.73077 / 40.5 | element 4 |
| 7 | 19.9999 | 2.44 | air | asphere |
| 8 | -118.8541 | 0.94 | 1.51742 / 52.43 | element 5 |
| 9 | 24.3828 | 2.3 | 2.00272 / 19.32 | element 6 |
| 10 | 44.7941 | 9.82 | air |  |
| 11 | 45.5422 | 3.05 | 1.95906 / 17.47 | element 7 |
| 12 | -176.2993 | 2.87 | air |  |
| 13 | infinity | 12.75 | air | stop |
| 14 | -42.6052 | 0.95 | 1.84666 / 23.78 | element 8 |
| 15 | 26.7889 | 4.14 | 1.72916 / 54.68 | element 9 |
| 16 | -33.747 | 0.25 | air |  |
| 17 | 109.0738 | 2.34 | 1.804 / 46.58 | element 10 |
| 18 | -116.3258 | 2.57 | air |  |
| 19 | 54.6146 | 2.8 | 2.001 / 29.13 | element 11 |
| 20 | 293.3249 | 1.55 | air |  |
| 21 | -85.7108 | 1 | 1.84666 / 23.78 | element 12 |
| 22 | 24.0427 | 2.8 | air |  |
| 23 | 28.1094 | 3.01 | 1.834 / 37.16 | element 13 |
| 24 | 75.4021 | 1 | air |  |
| 25 | infinity | 1.22 | 1.5168 / 64.2 |  |
| 26 | infinity | 23.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.84756919 | -2.1583493E-05 | 5.6957464E-06 | -6.5285272E-07 | 3.4020832E-08 | -6.1704618E-09 | 1.2766058E-09 | -1.0533986E-10 |
| 7 | -0.11562297 | -5.1936462E-05 | 1.0890206E-05 | -4.4664959E-06 | 8.4641678E-07 | -2.1908145E-07 | 4.0961581E-08 | -3.2411223E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 4 | 8.4305104E-12 | -1.3714082E-12 | 1.0328763E-13 | -1.2723307E-15 | -1.4682721E-17 | -8.0818418E-18 | 2.2163163E-19 |
| 7 | -1.0668652E-10 | 3.1674987E-11 | -1.3490464E-12 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.51 | mm | 0.206 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
