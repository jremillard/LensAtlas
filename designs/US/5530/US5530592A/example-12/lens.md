# Zoom lens, 11 elements, 1 to 12.65 mm, f/1.8 to 1.9

- lens: US5530592A/example-12
- source: US5530592A
- example: Example 12, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.65
- f_number: 1.8 to 1.9
- half_field_deg: 33.1 to 2.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 11
elements and one aspheric surface. The focal length is 1 to 12.65 mm at f/1.8 to 1.9, with a half
field of 33.1 to 2.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 33.1 | 0.17 | 6.38 | 2.54 | 0.8638421 |
| 2 | 3.42 | not given | not given | 3.8 | 1.96 | 2.49 | 1.704538 |
| 3 | 12.65 | 1.9 | 2.95 | 6.22 | 0.33 | 2.54 | 0.8763951 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.907 | 0.391 | 1.84666 / 23.8 | element 1 |
| 2 | 8.416 | 0.312 | air |  |
| 3 | 12.008 | 1.13 | 1.6968 / 55.5 | element 2 |
| 4 | -45.235 | 0.043 | air |  |
| 5 | 6.531 | 1.195 | 1.6968 / 55.5 | element 3 |
| 6 | 73.064 | d6 | air |  |
| 7 | 8.118 | 0.173 | 1.883 / 40.8 | element 4 |
| 8 | 1.73 | 0.861 | air |  |
| 9 | -2.748 | 0.152 | 1.6968 / 55.5 | element 5 |
| 10 | 3.014 | 0.217 | air |  |
| 11 | 3.614 | 0.434 | 1.84666 / 23.8 | element 6 |
| 12 | -11.227 | d12 | air |  |
| 13 | infinity | 1.413 | air | stop |
| 14 | 5.282 | 0.434 | 1.60311 / 60.7 | element 7, asphere |
| 15 | 15.536 | d15 | air |  |
| 16 | -5.179 | 0.434 | 1.51742 / 52.4 | element 8 |
| 17 | -4.751 | 0.032 | air |  |
| 18 | 6.988 | 0.195 | 1.80518 / 25.4 | element 9 |
| 19 | 3.039 | 0.76 | 1.48749 / 70.2 | element 10 |
| 20 | -5.586 | 0.032 | air |  |
| 21 | 3.239 | 0.543 | 1.48749 / 70.2 | element 11 |
| 22 | 13.677 | 0.869 | air |  |
| 23 | infinity | 0.543 | 1.51633 / 64.2 |  |
| 24 | infinity | 3.26 | 1.60342 / 38 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.00361 | -1.746E-03 | 4.681E-05 | 4.104E-05 | -3.32E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 3.42 | mm | 0.0137 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 12.65 | mm | 0.0506 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 12.5836). The
  patent means something else, or the number was misread.
