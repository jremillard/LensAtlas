# Zoom lens, 7 elements, 6.42 to 18.49 mm, f/1.87 to 3.39

- lens: US7403345B2/embodiment-5
- source: US7403345B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.42 to 18.49
- f_number: 1.87 to 3.39
- half_field_deg: 6.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and electronic imaging
apparatus using the same". It has 7 elements and 7 aspheric surfaces. The focal length is 6.42 to
18.49 mm at f/1.87 to 3.39, with a half field of 6.42 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.42002 | 1.8657 | 6.42001 | 15.06615 | 2.266 | 2.3547 | 3.40002 | 0.49999 |
| 2 | 11.01033 | 2.4657 | not given | 7.17979 | 6.47996 | 2.37949 | 2.48924 | 0.49993 |
| 3 | 18.48966 | 3.3907 | not given | 2.39997 | 11.11473 | 3.15731 | 1.66172 | 0.4999 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.9349 | 0.8 | 1.497 / 81.54 | element 1, asphere |
| 2 | 14.0068 | 0.4202 | 1.63494 / 23.22 | element 2 |
| 3 | 26.1436 | d3 | air | asphere |
| 4 | infinity | 0.3 | air | stop |
| 5 | 9.3008 | 1.7362 | 1.83481 / 42.71 | element 3, asphere |
| 6 | -22.3575 | 0.0791 | air | asphere |
| 7 | 5.7732 | 1.5976 | 2.04 / 40 | element 4 |
| 8 | 12.2011 | 0.15 | 1.9068 / 21.15 | element 5 |
| 9 | 3.2973 | d9 | air | asphere |
| 10 | -28.7396 | 0.5 | 1.73077 / 40.51 | element 6, asphere |
| 11 | 57.8428 | d11 | air |  |
| 12 | 88.1385 | 1.33 | 1.883 / 40.76 | element 7, asphere |
| 13 | -9.6 | d13 | air |  |
| 14 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -6.5076 | 0 | 7.3145E-07 | 3.2389E-09 |
| 3 | -10.1897 | 2.5563E-04 | -1.1974E-06 | 4.2009E-08 |
| 5 | -1.8853 | -2.8576E-04 | 2.3333E-06 | 0 |
| 6 | -79.0789 | -3.3949E-04 | 5.6336E-06 | 0 |
| 9 | -0.1243 | -2.0875E-03 | 8.0147E-05 | -1.7393E-05 |
| 10 | 0 | -4.0527E-04 | 6.6267E-06 | 0 |
| 12 | 0 | -3.024E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.42002 | mm | 0.0257 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 11.01033 | mm | 0.044 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 18.48966 | mm | 0.074 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
