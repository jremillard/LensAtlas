# Zoom lens, 8 elements, 5.8 to 14.499 mm, f/2.69 to 4.52

- lens: US10031322B2/example-8
- source: US10031322B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 14.499
- f_number: 2.69 to 4.52
- half_field_deg: 30.55 to 12.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Electronic image pickup system". It has 8
elements and 3 aspheric surfaces. The focal length is 5.8 to 14.499 mm at f/2.69 to 4.52, with a
half field of 30.55 to 12.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 5.80001 | 2.6926 | 30.55 | 14.09978 | 2.47558 | 3.07729 |
| 2 | 9.17026 | 3.523 | 20.05 | 8.00554 | 7.50212 | 4.13993 |
| 3 | 14.49938 | 4.5194 | 12.85 | 2.48873 | 3.24411 | 13.92316 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.1825 | 1.4 | 1.8061 / 40.92 | element 1, asphere |
| 2 | 7.3872 | 3.5 | air |  |
| 3 | infinity | 6.5 | 1.60311 / 60.64 |  |
| 4 | infinity | 6 | 1.60311 / 60.64 |  |
| 5 | infinity | 0.795 | air |  |
| 6 | -27.1461 | 0.8 | 1.72916 / 54.68 | element 2 |
| 7 | 20.2982 | 0.5273 | air |  |
| 8 | 17.2255 | 1.9 | 1.84666 / 23.78 | element 3 |
| 9 | 90.2451 | d9 | air |  |
| 10 | infinity | 0.8 | air | stop |
| 11 | 17.0416 | 1.9965 | 1.56384 / 60.67 | element 4, asphere |
| 12 | -13.7245 | 0.5 | air |  |
| 13 | 5.5039 | 3.7857 | 1.48749 / 70.23 | element 5 |
| 14 | -38.8943 | 0.8 | 1.69895 / 30.13 | element 6 |
| 15 | 4.2611 | d15 | air |  |
| 16 | 16.8715 | 2 | 1.48749 / 70.23 | element 7 |
| 17 | 96.4706 | d17 | air |  |
| 18 | -60.1937 | 2 | 1.56384 / 60.67 | element 8 |
| 19 | -11.5463 | 1.0039 | air | asphere |
| 20 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.8 | air |  |
| 22 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 23 | infinity | 1.0021 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.1308E-05 | 2.3428E-07 | -3.7916E-09 | 7.2819E-11 |
| 11 | 0 | -1.696E-04 | -1.0587E-06 | 5.6885E-08 | -2.0816E-10 |
| 19 | 0 | 2.9238E-04 | -1.4179E-05 | 6.7945E-07 | -1.6439E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.80001 | mm | 0.0232 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 9.17026 | mm | 0.0367 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 14.49938 | mm | 0.058 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
