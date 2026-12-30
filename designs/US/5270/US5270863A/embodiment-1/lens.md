# Zoom lens, 5 elements, 10 to 16 mm, f/4.5 to 5.5

- lens: US5270863A/embodiment-1
- source: US5270863A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 16
- f_number: 4.5 to 5.5
- half_field_deg: 23 to 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 5 elements with
spherical surfaces only. The focal length is 10 to 16 mm at f/4.5 to 5.5, with a half field of 23 to
14.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d10 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 4.5 | 23 | 7.825 | 2.893 | 4.166 | 1.143571 |
| 2 | not given | not given | not given | 5.119 | 4.508 | 5.256 | 1.143099 |
| 3 | 16 | 5.5 | 14.5 | 2.043 | 5.136 | 7.734 | 1.14247 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.6988 | 1 | 1.72916 / 54.68 | element 1 |
| 2 | 24.6193 | d2 | air |  |
| 3 | infinity | 0.2 | air | stop |
| 4 | 18.9362 | 1.6 | 1.79952 / 42.24 | element 2 |
| 5 | -15.4573 | 0.2 | air |  |
| 6 | 6.2535 | 2.0241 | 1.57309 / 42.57 | element 3 |
| 7 | -13.5326 | 3.6175 | 1.80518 / 25.43 | element 4 |
| 8 | 4.4917 | d8 | air |  |
| 9 | 16.4934 | 2.8 | 1.48749 / 70.2 | element 5 |
| 10 | -8.7881 | d10 | air |  |
| 11 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 16 | mm | 0.064 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table has a third setting S between the two, but the patent does not print its focal length.
  Its spaces are d2 = 5.119, d8 = 4.508, d10 = 5.256 mm.
- Stop: the patent marks this surface as the pupil.
