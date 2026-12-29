# Zoom lens, 10 elements, 28.8 to 78.501 mm, f/4.1 to 11.2

- lens: US5144489A/embodiment-16
- source: US5144489A
- example: Embodiment 16, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 78.501
- f_number: 4.1 to 11.2
- half_field_deg: 36.15 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact wide-angle zoom lens". It has 10 elements
and one aspheric surface. The focal length is 28.8 to 78.501 mm at f/4.1 to 11.2, with a half field
of 36.15 to 15.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.355 behind surface 10, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 28.8003 | 4.1 | 36.15 | 12.0787 | 2.758871 |
| 2 | 47.0003 | not given | not given | 5.7011 | 19.364947 |
| 3 | 78.5007 | 11.2 | 15.5 | 1.6514 | 48.116354 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.833 | 2.3 | 1.66755 / 42 | element 1 |
| 2 | 27.414 | 2.7 | air |  |
| 3 | -23.215 | 1.6 | 1.84042 / 43.3 | element 2 |
| 4 | 70.344 | 2 | air |  |
| 5 | 58.313 | 1.1 | 1.80411 / 46.5 | element 3 |
| 6 | 11.47 | 4.1 | 1.51823 / 59 | element 4 |
| 7 | -26.2 | 0.2 | air |  |
| 8 | 19.191 | 4 | 1.51823 / 59 | element 5 |
| 9 | -11.504 | 1.1 | 1.79631 / 40.9 | element 6 |
| 10 | -16.793 | 2.71 | air |  |
| 11 | infinity | 1.2 | 1.6228 / 57 | element 7 |
| 12 | -81.587 | d12 | air |  |
| 13 | -20.365 | 3.3 | 1.78797 / 47.5 | element 8 |
| 14 | -12.525 | 2.5 | air |  |
| 15 | -10.69 | 1.2 | 1.79668 / 45.4 | element 9 |
| 16 | -29.477 | 2.9 | air |  |
| 17 | -15.95 | 1.3 | 1.62041 / 60.1 | element 10 |
| 18 | -58.651 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | -4.884E-06 | 1.036E-07 | -5.858E-10 | 8.374E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8003 | mm | 0.115 | printed | lens table of Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 47.0003 | mm | 0.188 | printed | lens table of Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 78.5007 | mm | 0.314 | printed | lens table of Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies between the front and the rear part of the first lens
  group.
