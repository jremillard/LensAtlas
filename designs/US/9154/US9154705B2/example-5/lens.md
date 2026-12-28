# Zoom lens, 16 elements, 4.75 to 95.55 mm, f/3.43 to 5.71

- lens: US9154705B2/example-5
- source: US9154705B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.75 to 95.55
- f_number: 3.43 to 5.71
- half_field_deg: 41.34 to 2.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 16 elements and 6 aspheric surfaces. The focal length is 4.75 to 95.55 mm at f/3.43 to
5.71, with a half field of 41.34 to 2.29 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d23 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.75 | 3.43 | 41.335 | 0.8 | 41.85 | 3.78 | 4.03 | 5.77 |
| 2 | 35.08 | 5.08 | 6.15 | 43.57 | 13.69 | 15.78 | 7.41 | 3.81 |
| 3 | 262.81 | 6.63 | 0.835 | 69.73 | 1.6 | 13.55 | 19.25 | 1.45 |
| 4 | 12.88 | 3.96 | 16.33 | 21.66 | 23.53 | 8.4 | 7.72 | 4.98 |
| 5 | 95.55 | 5.71 | 2.29 | 60.55 | 8.57 | 19.23 | 9.21 | 1.55 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.235 | 1.4 | 1.83481 / 42.73 | element 1 |
| 2 | 47.421 | 0.01 | 1.56384 / 60.67 | element 2 |
| 3 | 47.421 | 6.7 | 1.497 / 81.54 | element 3 |
| 4 | -300.81 | 0.25 | air |  |
| 5 | 44.865 | 5.4 | 1.497 / 81.54 | element 4 |
| 6 | 354.346 | d6 | air |  |
| 7 | 124.378 | 0.8 | 1.883 / 40.76 | element 5 |
| 8 | 9.549 | 5.04 | air |  |
| 9 | -21.082 | 0.9 | 1.74156 / 49.21 | element 6, asphere |
| 10 | 85 | 0.15 | air | asphere |
| 11 | 35.203 | 2.74 | 1.92286 / 18.9 | element 7 |
| 12 | -35.203 | 0.01 | 1.56384 / 60.67 | element 8 |
| 13 | -35.203 | 0.7 | 1.83481 / 42.73 | element 9 |
| 14 | infinity | d14 | air |  |
| 15 | infinity | 0.3 | air | stop |
| 16 | 8.88 | 3.19 | 1.58233 / 59.3 | element 10, asphere |
| 17 | -30.463 | 0.6 | air | asphere |
| 18 | 12.311 | 2.03 | 1.57099 / 50.8 | element 11 |
| 19 | -309.773 | 0.01 | 1.56384 / 60.67 | element 12 |
| 20 | -309.773 | 0.5 | 1.90366 / 31.32 | element 13 |
| 21 | 7.154 | 1.41 | air |  |
| 22 | 13.88 | 1.94 | 1.497 / 81.54 | element 14 |
| 23 | -249.208 | d23 | air |  |
| 24 | -33.528 | 0.55 | 1.48749 / 70.23 | element 15 |
| 25 | 14.44 | d25 | air |  |
| 26 | 17.5 | 2.9 | 1.53071 / 55.69 | element 16, asphere |
| 27 | -17.747 | d27 | air | asphere |
| 28 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.53 | air |  |
| 30 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -1.18299E-04 | 6.14332E-07 | 3.18339E-09 | -1.35221E-11 |
| 10 | 0 | -1.38E-04 | 1.09702E-06 | 0 | 0 |
| 16 | 0 | -1.34805E-04 | -1.04724E-06 | -1.69878E-08 | 0 |
| 17 | 0 | 6.91534E-05 | -6.60048E-07 | 3.74372E-09 | 0 |
| 26 | 0 | 5.10852E-05 | -5.9663E-06 | 1.8624E-07 | 0 |
| 27 | 0 | 2.84587E-04 | -1.20457E-05 | 3.77138E-07 | -2.2855E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.75 | mm | 0.019 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.335 deg, position 1 | 3.64 | mm | 0.0728 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 35.08 | mm | 0.14 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 262.81 | mm | 1.05 | printed | TABLE-US-00005 or the text next to it |
| f_4 | focal length | position 4 | 12.88 | mm | 0.0515 | printed | TABLE-US-00005 or the text next to it |
| f_5 | focal length | position 5 | 95.55 | mm | 0.382 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
