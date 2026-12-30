# Zoom lens, 6 elements, 5.8 to 16.7 mm, f/3.6

- lens: US6853807B2/example-4
- source: US6853807B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 16.7
- f_number: 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Imaging device and digital camera using the
imaging device". It has 6 elements and 5 aspheric surfaces. The focal length is 5.8 to 16.7 mm at
f/3.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 | d11 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.8 | 3.6 | not given | 22.039 | 0.6 | 6.475 | 4.243 | 0.991774 |
| 2 | 11.6 | 3.6 | not given | 8.57 | 0.931 | 16.205 | 7.651 | 0.991911 |
| 3 | 16.7 | 3.6 | not given | 0.6 | 1 | 14.774 | 16.983 | 0.992047 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.542 | 1.2 | 1.4931 / 83.58 | element 1, asphere |
| 2 | 12.397 | 1.494 | air | asphere |
| 3 | infinity | 7 | 1.84666 / 23.82 |  |
| 4 | infinity | d4 | air |  |
| 5 | 7.238 | 2.651 | 1.713 / 53.93 | element 2 |
| 6 | 48.781 | 0.677 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 25.723 | 0.805 | 1.84666 / 23.82 | element 3, asphere |
| 9 | 10.714 | d9 | air | asphere |
| 10 | 42.281 | 2.322 | 1.4931 / 83.58 | element 4 |
| 11 | -13.537 | d11 | air |  |
| 12 | 19.872 | 0.8 | 1.84666 / 23.82 | element 5 |
| 13 | 8.858 | 0.1 | air |  |
| 14 | 6.329 | 2.301 | 1.48749 / 70.44 | element 6 |
| 15 | 16.784 | 0.996 | air | asphere |
| 16 | infinity | 2 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.144E-04 | 4.0741E-06 | -1.3254E-07 | 8.8372E-10 |
| 2 | 0 | -1.4549E-04 | -9.0366E-06 | 2.3593E-07 | -6.859E-09 |
| 8 | 0 | 6.0518E-04 | 2.2274E-05 | -5.4357E-06 | 2.4817E-07 |
| 9 | 0 | 1.3444E-03 | 6.8972E-05 | -9.4129E-06 | -5.3475E-07 |
| 15 | 0 | 1.2639E-03 | -1.1077E-05 | 4.8956E-06 | -1.6001E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 11.6 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 16.7 | mm | 0.0668 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: the patent prints the A10 of surface 9 as "-0.53475E=06". It is copied with the minus
  sign. With a plus sign all three positions focus about ten times sharper, so the sign is probably
  a misprint.
- Not sharp at the long end: the table marks surface 5 as an asphere too, but prints no terms for it.
  Another test (part 28): a plus sign of the A4 of surface 2 would also make the picture sharper.
