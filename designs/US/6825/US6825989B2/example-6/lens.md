# Zoom lens, 17 elements, 7.26 to 74.753 mm, f/2.8 to 3.5

- lens: US6825989B2/example-6
- source: US6825989B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 7.26 to 74.753
- f_number: 2.8 to 3.5
- half_field_deg: 38.45 to 4.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 17 elements and 3 aspheric
surfaces. The focal length is 7.26 to 74.753 mm at f/2.8 to 3.5, with a half field of 38.45 to 4.12
degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d17 | d22 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.26002 | 2.8 | 38.45 | 1.6999 | 38.83846 | 25.00055 | 1.49193 | 8.12406 | 4.61121 |
| 2 | 13.00003 | 3.4061 | not given | 10.56611 | 18.70163 | 15.77754 | 7.85215 | 8.9971 | 5.36097 |
| 3 | 23.30013 | 3.5 | 13.03 | 29.95684 | 9.09372 | 11.57455 | 11.9577 | 6.58794 | 6.51641 |
| 4 | 41.73069 | 3.5 | not given | 47.1401 | 4.72 | 7.61504 | 16.03342 | 5.19826 | 6.38966 |
| 5 | 74.75304 | 3.5 | 4.12 | 57.75352 | 2.59257 | 1.02237 | 23.12571 | 5.37687 | 4.90755 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.6786 | 2.6 | 1.84666 / 23.78 | element 1 |
| 2 | 82.277 | 0.2054 | air |  |
| 3 | 86.0098 | 6.6214 | 1.497 / 81.54 | element 2 |
| 4 | -623.7275 | 0.2 | air |  |
| 5 | 66.933 | 4.9709 | 1.6968 / 55.53 | element 3 |
| 6 | 242.1492 | d6 | air |  |
| 7 | -1681.4393 | 1.7 | 1.7725 / 49.6 | element 4 |
| 8 | 17.8527 | 8.598 | air |  |
| 9 | -59.5314 | 0.2 | 1.53508 / 40.94 | element 5, asphere |
| 10 | -119.6362 | 1.3 | 1.7725 / 49.6 | element 6 |
| 11 | 342.3608 | 4.1895 | air |  |
| 12 | -24.2842 | 1.179 | 1.48749 / 70.23 | element 7 |
| 13 | -101.868 | 4.5574 | 1.84666 / 23.78 | element 8 |
| 14 | -33.5232 | d14 | air |  |
| 15 | -17.5269 | 1.3 | 1.7725 / 49.6 | element 9 |
| 16 | -20.0488 | 1.0127 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 21.3027 | 5.1829 | 1.497 / 81.54 | element 10, asphere |
| 19 | -71.1108 | 0.074 | air |  |
| 20 | 64.9416 | 1.101 | 1.8061 / 40.92 | element 11 |
| 21 | 16.9316 | 5.1171 | 1.497 / 81.54 | element 12 |
| 22 | -53.384 | d22 | air |  |
| 23 | -52.6066 | 0.9 | 1.51633 / 64.14 | element 13 |
| 24 | 13.9038 | 3.2142 | 1.84666 / 23.78 | element 14 |
| 25 | 21.1652 | d25 | air |  |
| 26 | 30.4474 | 5.0612 | 1.497 / 81.54 | element 15, asphere |
| 27 | -27.3044 | 0.15 | air |  |
| 28 | 172.61 | 4.5076 | 1.618 / 63.33 | element 16 |
| 29 | -16.258 | 1 | 1.84666 / 23.78 | element 17 |
| 30 | -61.9158 | d30 | air |  |
| 31 | infinity | 16 | 1.51633 / 64.14 |  |
| 32 | infinity | 1 | air |  |
| 33 | infinity | 2.6 | 1.54771 / 62.84 |  |
| 34 | infinity | 1 | air |  |
| 35 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 36 | infinity | 1.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | 2.2129E-05 | 6.5725E-10 | 7.2804E-11 |
| 18 | 0 | -1.8979E-05 | 8.796E-09 | -1.5301E-10 |
| 26 | 0 | -1.7277E-05 | 3.9898E-09 | -5.5382E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.26002 | mm | 0.029 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 13.00003 | mm | 0.052 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 23.30013 | mm | 0.0932 | printed | lens table of Example 6 in text.md |
| f_4 | focal length | position 4 | 41.73069 | mm | 0.167 | printed | lens table of Example 6 in text.md |
| f_5 | focal length | position 5 | 74.75304 | mm | 0.299 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
