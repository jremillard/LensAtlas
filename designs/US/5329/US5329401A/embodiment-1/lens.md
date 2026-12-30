# Zoom lens, 13 elements, 15.45 to 27.3 mm, f/4.1

- lens: US5329401A/embodiment-1
- source: US5329401A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 27.3
- f_number: 4.1
- half_field_deg: 55.6 to 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Super wide angle zoom lens". It has 13 elements
and one aspheric surface. The focal length is 15.45 to 27.3 mm at f/4.1, with a half field of 55.6
to 38.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 15.45 | 4.1 | 55.6 | 21.412, asphere | 6.575 | 7.671 | 38.210732 |
| 2 | 24 | 4.1 | not given | 3.704 | 11.685 | 2.561 | 47.499271 |
| 3 | 27.3 | 4.1 | 38.2 | 0.398 | 13.61 | 0.636 | 50.998019 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.6 | 2.5 | 1.79668 / 45.4 | element 1 |
| 2 | 20.275 | 15.5 | air |  |
| 3 | -80.398 | 2 | 1.79668 / 45.4 | element 2 |
| 4 | 37.112 | 6 | air |  |
| 5 | 46.526 | 5.3 | 1.7495 / 35.2 | element 3 |
| 6 | -815.42 | d6 | air |  |
| 7 | 26.848 | 1.6 | 1.80384 / 33.9 | element 4 |
| 8 | 14.972 | 4.5 | 1.4645 / 65.8 | element 5 |
| 9 | 97.28 | 0.2 | air |  |
| 10 | 38.99 | 3 | 1.57501 / 41.4 | element 6 |
| 11 | -50.4 | d11 | air |  |
| 12 | -36.378 | 2.3 | 1.72825 / 28.3 | element 7 |
| 13 | -13.883 | 1.5 | 1.6968 / 55.6 | element 8 |
| 14 | 128.521 | d14 | air |  |
| 15 | 24.647 | 3 | 1.51454 / 54.6 | element 9 |
| 16 | 73.993 | 0.5 | air |  |
| 17 | 41.947 | 2 | 1.7847 / 26.1 | element 10 |
| 18 | 24.197 | 3.2 | air |  |
| 19 | -103.008 | 3 | 1.59319 / 67.9 | element 11 |
| 20 | -28.765 | 0.1 | air |  |
| 21 | 217.566 | 8 | 1.603 / 65.4 | element 12 |
| 22 | -15.505 | 2 | 1.86074 / 23 | element 13 |
| 23 | -30.196 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.9789E-06 | -3.9445E-09 | 2.4046E-12 | 3.156E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.211 | mm | 0.153 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.501 | mm | 0.19 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 27.3 | mm | 0.109 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.002 | mm | 0.204 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the aperture stop is on the object side of the third lens group, which
  begins with surface 12. Its distance is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
