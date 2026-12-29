# Zoom lens, 18 elements, 7.1 to 13.7 mm, f/4

- lens: US7280284B2/example-3
- source: US7280284B2
- example: Example 3 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.1 to 13.7
- f_number: 4
- half_field_deg: 57.35 to 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 18 elements and 4 aspheric
surfaces. The focal length is 7.1 to 13.7 mm at f/4, with a half field of 57.35 to 39.1 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 18, at the distance s18 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d18 | s18 | d30 |
|---|---|---|---|---|---|---|
| 1 | 7.1 | 4 | 57.35 | 19.9 | 16.7 | 33.6 |
| 2 | 9.6 | 4 | 48.95 | 10.2 | 8.6 | 40.4 |
| 3 | 13.7 | 4 | 39.1 | 1.7 | 1.1 | 51.8 |

The spaces d change between the positions. Their numbers are those of the surface before them. s18 is
the part of d18 in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.38 | 4 | 1.7859 / 44.2 | element 1 |
| 2 | 26.39 | 8.3 | air |  |
| 3 | 19.41 | 4 | 1.6935 / 53.18 | element 2, asphere |
| 4 | 9.03 | 11.6 | air | asphere |
| 5 | 58.69 | 2.7 | 1.883 / 40.76 | element 3 |
| 6 | 22.88 | 10.5 | air |  |
| 7 | -29.48 | 2 | 1.497 / 81.54 | element 4 |
| 8 | -116.05 | 0.2 | air |  |
| 9 | 31.08 | 8.5 | 1.54814 / 45.79 | element 5 |
| 10 | -53.55 | 0.3 | air |  |
| 11 | 48.04 | 1.6 | 1.497 / 81.54 | element 6 |
| 12 | 20.03 | 1.8 | air |  |
| 13 | 34.68 | 7.8 | 1.55715 / 40.9 | element 7 |
| 14 | -19.04 | 1.3 | 1.883 / 40.76 | element 8 |
| 15 | -52.67 | 6.8 | air |  |
| 16 | -37.33 | 1.2 | 1.71628 / 54.33 | element 9 |
| 17 | 20.49 | 2.4 | 1.87753 / 35.66 | element 10 |
| 18 | 109.36 | d18 | air |  |
| 19 | 13.86 | 3.6 | 1.51742 / 52.43 | element 11 |
| 20 | 60.31 | 1 | 1.883 / 40.76 | element 12 |
| 21 | 9.91 | 4.9 | 1.62004 / 36.26 | element 13 |
| 22 | -813.03 | 0.2 | air |  |
| 23 | 29.64 | 3.5 | 1.497 / 81.54 | element 14 |
| 24 | -22.01 | 1.1 | 1.717 / 47.92 | element 15 |
| 25 | 90.03 | 0.2 | air |  |
| 26 | 21.38 | 4.9 | 1.497 / 81.54 | element 16, asphere |
| 27 | -19.6 | 0.2 | air | asphere |
| 28 | -24 | 1.1 | 1.883 / 40.76 | element 17 |
| 29 | 21.52 | 5.2 | 1.48749 / 70.23 | element 18 |
| 30 | -15.06 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -3.8916 | 9.77E-06 | -4.37E-08 | 1.17E-10 | -1.27E-13 | 5.54E-17 |
| 4 | -0.8703 | -5.31E-05 | -3.19E-08 | -4.6E-11 | 9.59E-13 | -1.8E-15 |
| 26 | 0 | -2.74E-05 | 2.89E-07 | -6.4E-09 | 4.86E-11 | 0 |
| 27 | 0 | 5.49E-05 | 1.69E-07 | -7.78E-09 | 5.31E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.1 | mm | 0.051 | printed | the lens table of Example 3 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 33.6 | mm | 0.134 | printed | the lens table of Example 3 |
| f_2 | focal length | position 2 | 9.6 | mm | 0.051 | printed | the lens table of Example 3 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.4 | mm | 0.162 | printed | the lens table of Example 3 |
| f_3 | focal length | position 3 | 13.7 | mm | 0.0548 | printed | the lens table of Example 3 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.8 | mm | 0.207 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US007280284_Example03P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- An AI read the variable spaces from the text of the patent.
- The patent has the stop as a surface of its own in the space behind surface 18: 16.7, 8.6 and 1.1
  behind surface 18 at the three positions.
