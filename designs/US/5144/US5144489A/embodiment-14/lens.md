# Zoom lens, 10 elements, 29.8 to 78.502 mm, f/4.1 to 10.8

- lens: US5144489A/embodiment-14
- source: US5144489A
- example: Embodiment 14, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.8 to 78.502
- f_number: 4.1 to 10.8
- half_field_deg: 35.4 to 15.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact wide-angle zoom lens". It has 10 elements
and one aspheric surface. The focal length is 29.8 to 78.502 mm at f/4.1 to 10.8, with a half field
of 35.4 to 15.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.33 behind surface 10, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 29.8002 | 4.1 | 35.4 | 11.9272 | 3.505529 |
| 2 | 50.0008 | not given | not given | 5.1605 | 22.215972 |
| 3 | 78.5017 | 10.8 | 15.55 | 1.5363 | 48.615506 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.312 | 2.3 | 1.7335 / 51.1 | element 1 |
| 2 | 28.459 | 2.5 | air |  |
| 3 | -24.299 | 1.6 | 1.80411 / 46.5 | element 2 |
| 4 | 88.659 | 2 | air |  |
| 5 | 747.848 | 1.1 | 1.78797 / 47.5 | element 3 |
| 6 | 11.874 | 4.1 | 1.51823 / 59 | element 4 |
| 7 | -24.512 | 0.2 | air |  |
| 8 | 18.381 | 4 | 1.51823 / 59 | element 5 |
| 9 | -10.738 | 1.1 | 1.79631 / 40.9 | element 6 |
| 10 | -16.243 | 2.66 | air |  |
| 11 | infinity | 1.2 | 1.6228 / 57 | element 7 |
| 12 | -81.587 | d12 | air |  |
| 13 | -21.409 | 3.3 | 1.78797 / 47.5 | element 8 |
| 14 | -12.944 | 2.5 | air |  |
| 15 | -10.998 | 1.2 | 1.79668 / 45.4 | element 9 |
| 16 | -29.477 | 2.9 | air |  |
| 17 | -15.95 | 1.3 | 1.62041 / 60.1 | element 10 |
| 18 | -60.131 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | -5.098E-06 | 1.095E-07 | -6.103E-10 | 8.906E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.8002 | mm | 0.119 | printed | lens table of Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 50.0008 | mm | 0.2 | printed | lens table of Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 78.5017 | mm | 0.314 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies between the front and the rear part of the first lens
  group.
