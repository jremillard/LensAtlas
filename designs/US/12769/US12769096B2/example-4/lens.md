# Zoom lens, 19 elements, 18.54 to 52.02 mm, f/4.1

- lens: US12769096B2/example-4
- source: US12769096B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.54 to 52.02
- f_number: 4.1
- half_field_deg: 33.06 to 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
19 elements and 4 aspheric surfaces. The focal length is 18.54 to 52.02 mm at f/4.1, with a half
field of 33.06 to 14.5 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d22 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.54 | 4.1 | 33.06 | 1.77 | 15.99 | 8.91 | 0.94 | 18.59 |
| 2 | 28.08 | 4.1 | 25.43 | 8.62 | 9.15 | 6.25 | 5.57 | 16.62 |
| 3 | 52.02 | 4.1 | 14.5 | 15.46 | 2.31 | 1.5 | 14.63 | 12.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.238 | 1.5 | 1.94593 / 18 | element 1 |
| 2 | 38.273 | 11.17 | 1.5229 / 77.3 | element 2 |
| 3 | 113.206 | 0.16 | air |  |
| 4 | 41.159 | 6.82 | 1.68323 / 58.3 | element 3 |
| 5 | 137.188 | d5 | air |  |
| 6 | 88.705 | 0.54 | 1.883 / 40.8 | element 4 |
| 7 | 13.931 | 7.01 | air |  |
| 8 | -72.031 | 0.5 | 1.50714 / 79.8 | element 5 |
| 9 | 13.174 | 3.48 | 1.85045 / 23.9 | element 6 |
| 10 | 58.614 | 4.27 | air |  |
| 11 | -22.106 | 0.5 | 1.71878 / 55.5 | element 7 |
| 12 | 35.974 | d12 | air |  |
| 13 | infinity | 0.5 | air | stop |
| 14 | 15.376 | 0.95 | 1.74392 / 52.9 | element 8 |
| 15 | 11.785 | 3.99 | 1.52498 / 76.2 | element 9 |
| 16 | -133.417 | 0.46 | air |  |
| 17 | 50.446 | 2.07 | 1.58313 / 59.4 | element 10, asphere |
| 18 | -258.104 | 0.15 | air | asphere |
| 19 | -66.55 | 1 | 2.00069 / 25.5 | element 11 |
| 20 | -59.41 | 0.5 | air |  |
| 21 | 39.258 | 0.7 | 1.54072 / 47.2 | element 12 |
| 22 | 22.245 | d22 | air |  |
| 23 | 41.016 | 5.13 | 1.497 / 81.5 | element 13, asphere |
| 24 | -10.563 | 0.98 | 1.874 / 35.3 | element 14 |
| 25 | -30.758 | 0.91 | air |  |
| 26 | 96.388 | 5.76 | 1.58313 / 59.4 | element 15 |
| 27 | -15.98 | d27 | air | asphere |
| 28 | -292.3 | 1.62 | 1.94594 / 18 | element 16 |
| 29 | -40.135 | 0.27 | air |  |
| 30 | -30.784 | 0.75 | 1.883 / 40.8 | element 17 |
| 31 | 22.904 | d31 | air |  |
| 32 | 74.108 | 6.52 | 1.60203 / 66.7 | element 18 |
| 33 | -29.576 | 0.15 | air |  |
| 34 | -69.016 | 1.2 | 1.89286 / 20.4 | element 19 |
| 35 | -127.838 | 14.72 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 17 | 0 | -8.29802E-05 | -1.4457E-07 | -1.37689E-09 | 1.18506E-10 | 0 |
| 18 | 0 | -6.29971E-05 | 5.51771E-08 | -1.54404E-09 | 1.16279E-10 | 0 |
| 23 | 0 | -4.12727E-05 | 1.28381E-08 | 1.06216E-09 | -6.82156E-12 | 0 |
| 27 | 0 | 2.67715E-05 | 5.01729E-09 | 4.74863E-10 | 1.6125E-12 | -1.69264E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.54 | mm | 0.0742 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.72 | mm | 0.0589 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.06 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 28.08 | mm | 0.112 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.72 | mm | 0.0589 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 52.02 | mm | 0.208 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.72 | mm | 0.0589 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih_1` (calculated 10.8731): printed image height 13.66 is the nominal sensor
  half diagonal; the printed half angle 33.06 deg gives a real chief-ray height of 10.87 mm at wide
  (barrel distortion corrected electronically).
