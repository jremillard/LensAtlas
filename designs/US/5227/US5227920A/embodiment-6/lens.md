# Zoom lens, 6 elements, 39 to 63.101 mm, f/4.01 to 6.48

- lens: US5227920A/embodiment-6
- source: US5227920A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 63.101
- f_number: 4.01 to 6.48
- half_field_deg: 28.2 to 18.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 6 elements and one aspheric
surface. The focal length is 39 to 63.101 mm at f/4.01 to 6.48, with a half field of 28.2 to 18.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 8. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 39.0001 | 4.01 | 28.2 | 11.2726 | 12.208609 |
| 2 | 50.0003 | not given | not given | 7.6059 | 22.786329 |
| 3 | 63.1006 | 6.48 | 18.7 | 4.907 | 35.383545 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.111 | 1.8 | 1.713 / 53.9 | element 1 |
| 2 | 33.549 | 1.5 | air |  |
| 3 | -14.031 | 1.3 | 1.744 / 45 | element 2 |
| 4 | 14.031 | 4 | 1.5186 / 69.9 | element 3 |
| 5 | -11.781 | 0.2 | air |  |
| 6 | 59.921 | 2 | 1.51823 / 59 | element 4 |
| 7 | -27.98 | d7 | air |  |
| 8 | -31.172 | 2.1 | 1.74077 / 27.8 | element 5, asphere |
| 9 | -19.989 | 4 | air |  |
| 10 | -9.664 | 1.2 | 1.72 / 50.2 | element 6 |
| 11 | -40.46 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1 | 3.925E-05 | 1.301E-06 | -1.772E-08 | 1.695E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.0001 | mm | 0.156 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 50.0003 | mm | 0.2 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 63.1006 | mm | 0.252 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts the aperture stop immediately after the first lens group, which ends at
  surface 7. The space there changes. It does not say at what distance, so surface 8 next to it is
  used.
