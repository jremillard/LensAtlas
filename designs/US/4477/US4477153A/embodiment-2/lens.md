# Zoom lens, 11 elements, 20.5 to 34.5 mm

- lens: US4477153A/embodiment-2
- source: US4477153A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.5 to 34.5
- f_number: not given
- half_field_deg: 46.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Ultrawide angle zoom objective". It has 11
elements and one aspheric surface. The focal length is 20.5 to 34.5 mm, with a half field of 46.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d22 |
|---|---|---|---|---|---|
| 1 | 20.5 | not given | 46.5 | 25.13 | 36.500005 |
| 2 | 27 | not given | not given | 11.18 | 43.424951 |
| 3 | 34.5 | not given | not given | 1.61 | 51.421239 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.07 | 2.1 | 1.72342 / 38 | element 1, asphere |
| 2 | 20.1 | 8.89 | air |  |
| 3 | 149.05 | 3.78 | 1.59551 / 39.2 | element 2 |
| 4 | -105.86 | 1.94 | air |  |
| 5 | -83.21 | 1.94 | 1.7725 / 49.6 | element 3 |
| 6 | 32.87 | 5.9 | air |  |
| 7 | 41.09 | 3.55 | 1.80518 / 25.4 | element 4 |
| 8 | 223.27 | d8 | air |  |
| 9 | 44.57 | 5.85 | 1.7725 / 49.6 | element 5 |
| 10 | -358.59 | 2 | air |  |
| 11 | 57.24 | 5.85 | 1.8061 / 40.9 | element 6 |
| 12 | -63.91 | 2.88 | air |  |
| 13 | -27.34 | 3.06 | 1.84666 / 23.9 | element 7 |
| 14 | 591.72 | 3.26 | air |  |
| 15 | 707.2 | 2.36 | 1.618 / 63.4 | element 8 |
| 16 | -47.11 | 0.66 | air |  |
| 17 | -1883.81 | 1.6 | 1.834 / 37.2 | element 9 |
| 18 | 32.14 | 1.38 | air |  |
| 19 | -657.36 | 2.89 | 1.497 / 81.6 | element 10 |
| 20 | -26 | 0.1 | air |  |
| 21 | 234.25 | 2.65 | 1.48749 / 70.1 | element 11 |
| 22 | -47.96 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.38E-06 | -2.93E-09 | 4.37E-12 | -9.41E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.5 | mm | 0.082 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 27 | mm | 0.108 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 34.5 | mm | 0.138 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text names an angular field of up to 93 degrees at the wide end for the invention as a
  whole, not next to the table.
