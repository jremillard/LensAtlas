# Zoom lens, 7 elements, 6.42 to 18.489 mm, f/2 to 3.63

- lens: US7403345B2/lens-table-4
- source: US7403345B2
- example: Lens table 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.42 to 18.489
- f_number: 2 to 3.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and electronic imaging
apparatus using the same". It has 7 elements and 7 aspheric surfaces. The focal length is 6.42 to
18.489 mm at f/2 to 3.63. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 4 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.41994 | 1.9985 | not given | 15.17457 | 1.90216 | 2.52277 | 2.98667 | 0.5 |
| 2 | 11.0101 | 2.6417 | not given | 7.44838 | 6.00854 | 2.40859 | 2.17222 | 0.50006 |
| 3 | 18.4894 | 3.6284 | not given | 2.70819 | 10.63598 | 3.03504 | 1.6 | 0.49954 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.7119 | 0.8 | 1.497 / 81.54 | element 1, asphere |
| 2 | 15.4002 | 0.3349 | 1.63494 / 23.22 | element 2 |
| 3 | 22.7796 | d3 | air | asphere |
| 4 | infinity | 0.3 | air | stop |
| 5 | 7.7949 | 1.8356 | 1.83481 / 42.71 | element 3, asphere |
| 6 | -25.0309 | 0.0791 | air | asphere |
| 7 | 7.5236 | 1.7065 | 1.883 / 40.76 | element 4 |
| 8 | -46.068 | 0.5 | 1.83917 / 23.86 | element 5 |
| 9 | 3.5999 | d9 | air | asphere |
| 10 | -293.7224 | 0.5 | 1.73077 / 40.51 | element 6, asphere |
| 11 | 19.9208 | d11 | air |  |
| 12 | 68.7493 | 1.3578 | 1.883 / 40.76 | element 7, asphere |
| 13 | -9.6 | d13 | air |  |
| 14 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 1.6574 | 0 | 1.3203E-05 | -1.2899E-07 |
| 3 | -10.1025 | -8.1196E-05 | 1.2184E-05 | -9.7163E-08 |
| 5 | -1.1112 | -1.2637E-04 | -1.143E-06 | 0 |
| 6 | -82.5216 | -1.6302E-04 | 1.9882E-06 | 0 |
| 9 | 0.0311 | -1.6562E-03 | 5.6636E-05 | -1.5248E-05 |
| 10 | 0 | -4.2171E-04 | 1.3121E-05 | 0 |
| 12 | 0 | -2.7551E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.41994 | mm | 0.0257 | printed | lens table of Lens table 4 in text.md |
| f_2 | focal length | position 2 | 11.0101 | mm | 0.044 | printed | lens table of Lens table 4 in text.md |
| f_3 | focal length | position 3 | 18.4894 | mm | 0.074 | printed | lens table of Lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
