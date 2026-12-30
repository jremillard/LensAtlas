# Zoom lens, 6 elements, 10 to 20 mm, f/5 to 7.1

- lens: US5270863A/embodiment-2
- source: US5270863A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 20
- f_number: 5 to 7.1
- half_field_deg: 23 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements with
spherical surfaces only. The focal length is 10 to 20 mm at f/5 to 7.1, with a half field of 23 to
12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 5 | 23 | 9.43 | 5.328 | 5.478 | 1.160832 |
| 2 | not given | not given | not given | 5.226 | 7.362 | 7.648 | 1.161249 |
| 3 | 20 | 7.1 | 12 | 1 | 5.281 | 13.985 | 1.16158 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.4524 | 1 | 1.7725 / 49.66 | element 1 |
| 2 | 6.9847 | 3.1376 | air |  |
| 3 | 9.6056 | 1.9 | 1.80518 / 25.43 | element 2 |
| 4 | 13.8184 | d4 | air |  |
| 5 | infinity | 0.2 | air | stop |
| 6 | 16.2959 | 1.6 | 1.79952 / 42.24 | element 3 |
| 7 | -16.3073 | 0.2 | air |  |
| 8 | 7.1803 | 2.0082 | 1.57309 / 42.57 | element 4 |
| 9 | -10.5937 | 3.1891 | 1.80518 / 25.43 | element 5 |
| 10 | 5.2586 | d10 | air |  |
| 11 | 28.3967 | 1.9 | 1.56732 / 42.83 | element 6 |
| 12 | -24.1392 | d12 | air |  |
| 13 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 20 | mm | 0.08 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table has a third setting S between the two, but the patent does not print its focal length.
  Its spaces are d4 = 5.226, d10 = 7.362, d12 = 7.648 mm.
- Stop: the patent marks this surface as the pupil.
