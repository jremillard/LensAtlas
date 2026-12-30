# Zoom lens, 10 elements, 4.450 to 41.830 mm, f/3.156 to 5.710

- lens: US8369023B2/embodiment-3
- source: US8369023B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.450 to 41.830
- f_number: 3.156 to 5.710
- half_field_deg: 41.231 to 5.327
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Lens system and image capturing device
having the same". It has 10 elements and 8 aspheric surfaces. The focal length is 4.450 to 41.830 mm
at f/3.156 to 5.710, with a half field of 41.231 to 5.327 degrees.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.450 | 3.156 | 41.231 | 0.804 | 13.178 | 4.121 | 3.122 |
| 2 | 13.350 | 4.824 | 16.285 | 8.548 | 5.753 | 11.039 | 3.000 |
| 3 | 41.830 | 5.710 | 5.327 | 18.569 | 1.000 | 14.448 | 2.128 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.874 | 0.9 | 1.92286 / 20.8804 | element 1 |
| 2 | 17.548 | 2.84 | 1.496997 / 81.6084 | element 2 |
| 3 | 55.6 | 0.1 | air |  |
| 4 | 25.753 | 2.08 | 1.823971 / 44.9902 | element 3, asphere |
| 5 | 91 | d5 | air | asphere |
| 6 | -277.233 | 0.6 | 1.884126 / 40.5408 | element 4 |
| 7 | 6.255 | 2.4 | air |  |
| 8 | -40.582 | 0.5 | 1.792856 / 47.8723 | element 5, asphere |
| 9 | 9.858 | 0.26 | air | asphere |
| 10 | 9.32 | 1.72 | 1.92286 / 20.8804 | element 6 |
| 11 | 99 | d11 | air |  |
| 12 | infinity | 0.3 | air |  |
| 13 | 4.617 | 1.61 | 1.582273 / 51.5338 | element 7, asphere, stop |
| 14 | -14.455 | 0.12 | air | asphere |
| 15 | 5.622 | 1.33 | 1.660467 / 58.0682 | element 8 |
| 16 | -100 | 0.47 | 1.852471 / 27.4978 | element 9 |
| 17 | 3.234 | d17 | air |  |
| 18 | 30.373 | 1.76 | 1.6935 / 53.2008 | element 10, conic |
| 19 | -14 | d19 | air | conic |
| 20 | infinity | 0.3 | 1.516798 / 64.1983 |  |
| 21 | infinity | 0.3 | air |  |
| 22 | infinity | 0.5 | 1.516798 / 64.1983 |  |
| 23 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.65396 | -5.364244E-06 | 1.019051E-08 | 0 | 0 |
| 5 | -50 | -3.995928E-06 | 1.324739E-08 | 0 | 0 |
| 8 | -17.47272 | -5.380284E-04 | 6.459203E-05 | -1.826165E-06 | 2.207213E-08 |
| 9 | -9.67537 | 6.443796E-04 | 3.352423E-05 | -8.687407E-07 | 0 |
| 13 | -0.82493 | 3.811616E-04 | -6.217054E-06 | 1.928185E-05 | -3.307176E-07 |
| 14 | -9.84891 | 7.199459E-04 | 5.683928E-06 | 1.919705E-05 | 0 |
| 18 | -35.221432 | 0 | 0 | 0 | 0 |
| 19 | 0.97896 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.450 | mm | 0.0178 | printed | embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4 | mm | 0.02 | printed | embodiment 3 in text.md |
| f_2 | focal length | position 2 | 13.350 | mm | 0.0534 | printed | embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4 | mm | 0.022 | printed | embodiment 3 in text.md |
| f_3 | focal length | position 3 | 41.830 | mm | 0.167 | printed | embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4 | mm | 0.0221 | printed | embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names a second state, "single focus", in which other lenses stand in place of surfaces
  13 to 16. It is not in this file.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
