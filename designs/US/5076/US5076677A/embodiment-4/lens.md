# Zoom lens, 8 elements, 28.8 to 68.5 mm, f/3.6 to 4.6

- lens: US5076677A/embodiment-4
- source: US5076677A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 68.5
- f_number: 3.6 to 4.6
- half_field_deg: 38.25 to 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 8 elements and one aspheric
surface. The focal length is 28.8 to 68.5 mm at f/3.6 to 4.6, with a half field of 38.25 to 17.4
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 | d17 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.6 | 38.25 | 42.5225 | -0.35 | 42.5153 |
| 2 | 50 | not given | not given | 13.1557 | 3.5 | 55.2473 |
| 3 | 68.5 | 4.6 | 17.4 | 2.3813 | 7.5 | 65.7174 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 278.447 | 1.8 | 1.77279 / 49.44 | element 1 |
| 2 | 21.561 | 4.2 | air |  |
| 3 | 42.91 | 2 | 1.50137 / 56.4 | element 2, asphere |
| 4 | 25.753 | 4.6 | air |  |
| 5 | 33.778 | 5.4 | 1.68893 / 31.07 | element 3 |
| 6 | 187.609 | d6 | air |  |
| 7 | infinity | 0.75 | air | stop |
| 8 | 49.279 | 3.5 | 1.51835 / 60.23 | element 4 |
| 9 | -165.377 | 0.1 | air |  |
| 10 | 28.101 | 3.3 | 1.48749 / 70.45 | element 5 |
| 11 | 134.273 | 0.1 | air |  |
| 12 | 22.853 | 5.6 | 1.48749 / 70.41 | element 6 |
| 13 | -68.286 | 7 | 1.80384 / 33.92 | element 7 |
| 14 | 17.064 | 2.3 | air |  |
| 15 | -326.217 | 2.65 | 1.57501 / 41.42 | element 8 |
| 16 | -29.744 | d16 | air |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.133E-05 | 2.057E-08 | -2.132E-11 | 1.642E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 68.5 | mm | 0.274 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
