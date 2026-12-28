# Camera lens, 12 elements, 51.018 mm, f/1.03

- lens: US11841486B2/example-9
- source: US11841486B2
- example: Example 9, TABLE-US-00033 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.018
- f_number: 1.03
- half_field_deg: 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
12 elements and 2 aspheric surfaces. The focal length is 51.018 mm at f/1.03, with a half field of
15.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -193.76114 | 2.4 | 1.5476 / 46.08 | element 1 |
| 2 | 75.97796 | 9.081 | air |  |
| 3 | 189.01581 | 10 | 1.497 / 81.61 | element 2 |
| 4 | -105.13621 | 1.01 | air |  |
| 5 | 56.49917 | 5.721 | 1.92119 / 23.96 | element 3 |
| 6 | 104.36406 | 0.2 | air |  |
| 7 | 43.70727 | 10.385 | 1.497 / 81.61 | element 4 |
| 8 | 340.80096 | 0.2 | air |  |
| 9 | 32.58246 | 9.094 | 1.75819 / 43.78 | element 5 |
| 10 | 73.72282 | 1.5 | 1.78472 / 25.68 | element 6 |
| 11 | 32.68245 | 2.542 | air |  |
| 12 | 61.75401 | 1.5 | 1.89286 / 20.36 | element 7 |
| 13 | 22.414 | 7 | air |  |
| 14 | infinity | 11 | air | stop |
| 15 | -16.41866 | 2.693 | 1.68948 / 31.02 | element 8, asphere |
| 16 | -22.85517 | 0.2 | air | asphere |
| 17 | 45.64284 | 6.105 | 1.883 / 39.22 | element 9 |
| 18 | -33.87303 | 1.11 | 1.68877 / 30.8 | element 10 |
| 19 | 33.14697 | 1.132 | air |  |
| 20 | 52.16226 | 8.77 | 1.883 / 39.22 | element 11 |
| 21 | -21.4405 | 1.21 | 1.59203 / 38.8 | element 12 |
| 22 | -202.15701 | 15.401 | air |  |
| 23 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 15 | 0 | 2.5050662E-05 | 1.6399123E-05 | -2.7037336E-06 | 2.2716407E-08 | 7.0481328E-08 | -7.0934969E-09 | -9.1743883E-10 |
| 16 | 0 | 2.1927553E-05 | 1.6962214E-05 | -3.5614573E-06 | 1.6637583E-07 | 7.6462842E-08 | -1.1129036E-08 | -5.7804163E-10 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 15 | 1.7293397E-10 | 5.1834973E-12 | -2.1727289E-12 | 1.7187231E-14 | 1.5404695E-14 | -4.2947569E-16 | -5.8157492E-17 |
| 16 | 1.9360903E-10 | -1.4806257E-12 | -1.7572338E-12 | 5.7682678E-14 | 9.0145899E-15 | -4.1936383E-16 | -2.4764768E-17 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 15 | 2.3258567E-18 | 9.0773374E-20 | -4.3526649E-21 |
| 16 | 1.3542989E-18 | 2.8368189E-20 | -1.6904315E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.018 | mm | 0.204 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
