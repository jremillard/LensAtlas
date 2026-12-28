# Zoom lens, 16 elements, 4.76 to 95.45 mm, f/3.47 to 5.78

- lens: US9154705B2/example-4
- source: US9154705B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.76 to 95.45
- f_number: 3.47 to 5.78
- half_field_deg: 41.37 to 2.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 16 elements and 5 aspheric surfaces. The focal length is 4.76 to 95.45 mm at f/3.47 to
5.78, with a half field of 41.37 to 2.31 degrees. The table gives 5 positions.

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
| 1 | 4.76 | 3.47 | 41.37 | 0.8 | 40.21 | 5.23 | 2.57 | 6.9 |
| 2 | 35 | 5.3 | 6.23 | 43.31 | 12.59 | 20.02 | 4.3 | 4.47 |
| 3 | 262.22 | 6.63 | 0.84 | 68.15 | 1.84 | 17.04 | 16.5 | 1.69 |
| 4 | 12.9 | 4.09 | 16.47 | 21.38 | 20.58 | 12.15 | 3.24 | 6.35 |
| 5 | 95.45 | 5.78 | 2.305 | 59.26 | 8.39 | 22.83 | 7.67 | 1.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.457 | 1.4 | 1.83481 / 42.73 | element 1 |
| 2 | 46.107 | 0.01 | 1.56384 / 60.67 | element 2 |
| 3 | 46.107 | 6.7 | 1.497 / 81.54 | element 3 |
| 4 | -292.51 | 0.25 | air |  |
| 5 | 43.809 | 5.35 | 1.497 / 81.54 | element 4 |
| 6 | 364.455 | d6 | air |  |
| 7 | 126.352 | 0.8 | 1.883 / 40.76 | element 5 |
| 8 | 9.532 | 4.43 | air |  |
| 9 | -24.685 | 0.8 | 1.74156 / 49.21 | element 6 |
| 10 | 27.857 | 0.82 | air | asphere |
| 11 | 21.305 | 2.71 | 1.92286 / 18.9 | element 7 |
| 12 | -104.232 | 0.01 | 1.56384 / 60.67 | element 8 |
| 13 | -104.232 | 0.75 | 1.83481 / 42.73 | element 9 |
| 14 | 104.232 | d14 | air |  |
| 15 | infinity | 0.3 | air | stop |
| 16 | 10.194 | 2.7 | 1.58233 / 59.3 | element 10, asphere |
| 17 | -67.288 | 1.57 | air | asphere |
| 18 | 13.039 | 1.8 | 1.51633 / 64.14 | element 11 |
| 19 | 65.545 | 0.01 | 1.56384 / 60.67 | element 12 |
| 20 | 65.545 | 0.75 | 1.90366 / 31.32 | element 13 |
| 21 | 8.184 | 1.5 | air |  |
| 22 | 13.882 | 1.9 | 1.497 / 81.54 | element 14 |
| 23 | -36.279 | d23 | air |  |
| 24 | -37.684 | 0.8 | 1.51633 / 64.14 | element 15 |
| 25 | 12 | d25 | air |  |
| 26 | 14.946 | 3.08 | 1.53071 / 55.69 | element 16, asphere |
| 27 | -17.484 | d27 | air | asphere |
| 28 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.53 | air |  |
| 30 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -9.94201E-06 | 2.48173E-07 | 0 |
| 16 | 0 | -6.81118E-05 | -6.74071E-08 | 4.69153E-09 |
| 17 | 0 | 5.17518E-05 | 2.30808E-07 | 8.08262E-09 |
| 26 | 0 | -3.07038E-05 | 0 | 0 |
| 27 | 0 | 7.9492E-05 | -2.93829E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.76 | mm | 0.019 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.37 deg, position 1 | 3.64 | mm | 0.0728 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 262.22 | mm | 1.05 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 12.9 | mm | 0.0516 | printed | TABLE-US-00004 or the text next to it |
| f_5 | focal length | position 5 | 95.45 | mm | 0.382 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
