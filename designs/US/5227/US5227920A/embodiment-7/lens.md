# Zoom lens, 6 elements, 39 to 63.1 mm, f/4 to 6.46

- lens: US5227920A/embodiment-7
- source: US5227920A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 63.1
- f_number: 4 to 6.46
- half_field_deg: 28.3 to 18.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 6 elements and one aspheric
surface. The focal length is 39 to 63.1 mm at f/4 to 6.46, with a half field of 28.3 to 18.85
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
| 1 | 39.0003 | 4 | 28.3 | 10.1954 | 14.421174 |
| 2 | 50.0004 | not given | not given | 6.3268 | 26.11618 |
| 3 | 63.1005 | 6.46 | 18.85 | 3.4793 | 40.044915 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.693 | 1.8 | 1.6968 / 55.6 | element 1 |
| 2 | 29.737 | 1.7 | air |  |
| 3 | -15.115 | 1.3 | 1.744 / 45 | element 2 |
| 4 | 13.878 | 4.4 | 1.5186 / 69.9 | element 3 |
| 5 | -12.55 | 0.2 | air |  |
| 6 | 38.818 | 2 | 1.56384 / 60.7 | element 4 |
| 7 | -38.818 | d7 | air |  |
| 8 | -21.394 | 2.1 | 1.7495 / 35 | element 5 |
| 9 | -13.074 | 3 | air |  |
| 10 | -9.525 | 1.2 | 1.713 / 53.9 | element 6, asphere |
| 11 | -66.661 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -1 | -1.024E-04 | -4.683E-07 | 5.245E-09 | -6.514E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.0003 | mm | 0.156 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 50.0004 | mm | 0.2 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 63.1005 | mm | 0.252 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts the aperture stop immediately after the first lens group, which ends at
  surface 7. The space there changes. It does not say at what distance, so surface 8 next to it is
  used.
