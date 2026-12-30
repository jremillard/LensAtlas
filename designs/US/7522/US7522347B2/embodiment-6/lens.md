# Zoom lens, 7 elements, 6.42 to 18.49 mm, f/1.84 to 3.38

- lens: US7522347B2/embodiment-6
- source: US7522347B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.42 to 18.49
- f_number: 1.84 to 3.38
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and electronic imaging
apparatus using the same". It has 7 elements and 7 aspheric surfaces. The focal length is 6.42 to
18.49 mm at f/1.84 to 3.38. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.6.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.42001 | 1.8421 | not given | 14.83968 | 1.89368 | 2.48563 | 3.31078 | 0.50015 |
| 2 | 11.01031 | 2.4257 | not given | 7.18523 | 6.35451 | 2.12545 | 2.34496 | 0.50001 |
| 3 | 18.48963 | 3.3791 | not given | 2.75812 | 10.5089 | 3.45724 | 1.59995 | 0.49931 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.0769 | 0.8 | 1.497 / 81.54 | element 1, asphere |
| 2 | 13.0399 | 0.4353 | 1.63494 / 23.22 | element 2 |
| 3 | 20.2304 | d3 | air | asphere |
| 4 | infinity | 0.3 | air | stop |
| 5 | 8.3137 | 1.8433 | 1.83481 / 42.71 | element 3, asphere |
| 6 | -28.3034 | 0.0791 | air | asphere |
| 7 | 7.289 | 1.7325 | 1.83481 / 42.71 | element 4, asphere |
| 8 | -234.951 | 0.4 | 1.8081 / 22.76 | element 5 |
| 9 | 3.945 | d9 | air |  |
| 10 | -66.2077 | 0.5 | 1.52542 / 55.78 | element 6, asphere |
| 11 | 15.5 | d11 | air |  |
| 12 | 48.9767 | 1.38 | 1.83481 / 42.71 | element 7, asphere |
| 13 | -9.8 | d13 | air |  |
| 14 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -1.7279 | 0 | 5.248E-06 | -6.5711E-08 |
| 3 | -3.2269 | -1.3187E-05 | 6.6781E-06 | -5.4466E-08 |
| 5 | -1.8346 | -3.1046E-04 | -2.2024E-05 | -1.4954E-07 |
| 6 | -5.2682 | -3.7806E-04 | -3.7399E-06 | -2.7381E-07 |
| 7 | 0.1385 | 6.1956E-05 | 1.9211E-05 | 7.5338E-07 |
| 10 | 0 | -5.4575E-04 | 1.3347E-05 | 0 |
| 12 | 0 | -2.7359E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.42001 | mm | 0.0257 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 11.01031 | mm | 0.044 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 18.48963 | mm | 0.074 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints the height y07 = 2.52 mm at seven tenths of the largest image height.
