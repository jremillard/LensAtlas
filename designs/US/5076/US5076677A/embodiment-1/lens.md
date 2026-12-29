# Zoom lens, 8 elements, 28.8 to 68.5 mm, f/3.6 to 4.6

- lens: US5076677A/embodiment-1
- source: US5076677A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 68.5
- f_number: 3.6 to 4.6
- half_field_deg: 38.2 to 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 8 elements and one aspheric
surface. The focal length is 28.8 to 68.5 mm at f/3.6 to 4.6, with a half field of 38.2 to 17.4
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
| 1 | 28.8 | 3.6 | 38.2 | 41.5241 | -0.4403 | 40.5564 |
| 2 | 50 | not given | not given | 12.6069 | 3.9997 | 52.4443 |
| 3 | 68.5 | 4.6 | 17.4 | 1.9974 | 5.9997 | 64.6927 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 170.505 | 1.8 | 1.77279 / 49.45 | element 1 |
| 2 | 22.464 | 5.8 | air |  |
| 3 | 66.081 | 2 | 1.50137 / 56.41 | element 2, asphere |
| 4 | 28.454 | 4.1 | air |  |
| 5 | 34.055 | 5.4 | 1.68893 / 31.08 | element 3 |
| 6 | 175.461 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 38.533 | 4 | 1.48749 / 70.41 | element 4 |
| 9 | -90.438 | 0.1 | air |  |
| 10 | 29.295 | 3.1 | 1.48749 / 70.41 | element 5 |
| 11 | 67.165 | 0.1 | air |  |
| 12 | 20.749 | 5.5 | 1.4645 / 65.77 | element 6 |
| 13 | -79.477 | 7.05 | 1.80384 / 33.92 | element 7 |
| 14 | 16.202 | 2.5 | air |  |
| 15 | 392.241 | 3 | 1.57501 / 41.42 | element 8 |
| 16 | -35.608 | d16 | air |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 8.008E-06 | 5.53E-09 | 1.571E-11 | 5.697E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 68.5 | mm | 0.274 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
