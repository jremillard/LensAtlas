# Zoom lens, 14 elements, 1 to 5.6 mm, f/1.4 to 1.9

- lens: US4812024A/example-4
- source: US4812024A
- example: Example 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 5.6
- f_number: 1.4 to 1.9
- half_field_deg: 23.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 1 to 5.6 mm at f/1.4 to 1.9, with a half field of 23.8 degrees.
The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 23.8 | 0.1337 | 2.2632 | 0.2013 | 0.754213 |
| 2 | 5.6 | 1.9 | not given | 2.1554 | 0.3071 | 0.1358 | 0.754293 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.7546 | 0.1343 | 1.80518 / 25.4 | element 1 |
| 2 | 3.4413 | 0.5908 | 1.51633 / 64.1 | element 2 |
| 3 | -9.5301 | 0.0161 | air |  |
| 4 | 2.7632 | 0.3867 | 1.60311 / 60.7 | element 3 |
| 5 | 11.2168 | d5 | air |  |
| 6 | 14.3049 | 0.0859 | 1.713 / 53.8 | element 4 |
| 7 | 1.2157 | 0.3111 | air |  |
| 8 | -1.6307 | 0.0859 | 1.713 / 53.8 | element 5 |
| 9 | 1.6315 | 0.2578 | 1.84666 / 23.9 | element 6 |
| 10 | -82.054 | d10 | air |  |
| 11 | -2.373 | 0.0967 | 1.713 / 53.8 | element 7 |
| 12 | -14.7996 | d12 | air |  |
| 13 | 12.7764 | 0.419 | 1.6968 / 55.5 | element 8 |
| 14 | -2.0921 | 0.1074 | air |  |
| 15 | infinity | 0.2149 | air | stop |
| 16 | 3.7329 | 0.333 | 1.65844 / 50.9 | element 9 |
| 17 | -7.6025 | 0.1448 | air |  |
| 18 | -2.3838 | 0.1074 | 1.80518 / 25.4 | element 10 |
| 19 | -13.7788 | 0.0161 | air |  |
| 20 | 3.2163 | 0.2363 | 1.65844 / 50.9 | element 11 |
| 21 | 26.3335 | 1.7188 | air |  |
| 22 | 9.5453 | 0.0859 | 1.80518 / 25.4 | element 12 |
| 23 | 1.9093 | 0.0654 | air |  |
| 24 | 3.0351 | 0.333 | 1.56384 / 60.7 | element 13 |
| 25 | -3.035 | 0.0161 | air |  |
| 26 | 2.1092 | 0.3008 | 1.51742 / 52.4 | element 14 |
| 27 | -11.8616 | 0.4297 | air |  |
| 28 | infinity | 0.5908 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 5.6 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
