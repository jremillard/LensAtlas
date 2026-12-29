# Zoom lens, 10 elements, 36 to 131 mm, f/3.57 to 10.12

- lens: US4909613A/example-2
- source: US4909613A
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 131
- f_number: 3.57 to 10.12
- half_field_deg: 30.5 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 36 to 131 mm at f/3.57 to 10.12, with a half field of 30.5 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d19 |
|---|---|---|---|---|---|
| 1 | 36 | 3.57 | 30.5 | 11.289 | 1.384392 |
| 2 | 60.597 | not given | not given | 4.907 | 22.221416 |
| 3 | 131 | 10.12 | 12 | 1.116 | 57.286528 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.061 | 2.6 | 1.80518 / 25.5 | element 1 |
| 2 | 64.571 | 2.42 | air |  |
| 3 | -23.719 | 3.82 | 1.7725 / 49.6 | element 2 |
| 4 | 830.573 | 2.91 | air |  |
| 5 | 23.243 | 2.1 | 1.61765 / 55.2 | element 3 |
| 6 | -31.649 | 0.3 | air | asphere |
| 7 | -22.672 | 0.8 | 1.8503 / 32.2 | element 4 |
| 8 | 29.697 | 0.3 | air |  |
| 9 | 71.601 | 2.1 | 1.58913 / 61.3 | element 5 |
| 10 | -18.11 | 0.2 | air |  |
| 11 | 35.223 | 2.1 | 1.58913 / 61.3 | element 6 |
| 12 | -41.908 | d12 | air | asphere |
| 13 | -82.219 | 3.4 | 1.5927 / 35.5 | element 7 |
| 14 | -21.081 | 2.4 | air |  |
| 15 | -23.454 | 1.1 | 1.7725 / 49.6 | element 8 |
| 16 | 130.621 | 5.4 | air |  |
| 17 | -14.113 | 1.5 | 1.7725 / 49.6 | element 9 |
| 18 | 343.982 | 5.1 | 1.80518 / 25.5 | element 10 |
| 19 | -37.839 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 1.59205E-06 | 1.7935E-08 | -1.96709E-10 |
| 12 | 0 | 4.69171E-07 | 1.15662E-07 | -1.63555E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 60.597 | mm | 0.242 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 101.997). The
  printed 131 is probably a misprint of 102: the heading of the example says f = 36 to 102, and the
  spaces give 102.0.
