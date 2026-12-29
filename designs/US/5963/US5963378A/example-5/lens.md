# Zoom lens, 14 elements, 1 to 10 mm, f/1.65 to 2.35

- lens: US5963378A/example-5
- source: US5963378A
- example: Example 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.65 to 2.35
- half_field_deg: 28.05 to 3.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 1 to 10 mm at f/1.65 to 2.35, with a half field of 28.05 to 3.05
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.05 | 0.15 | 4.67 | 1.93 | 0.658025 |
| 2 | 4.89 | not given | not given | 3.67 | 1.16 | 1.29 | 1.306966 |
| 3 | 10 | 2.35 | 3.05 | 4.66 | 0.17 | 1.93 | 0.653976 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.963 | 0.2 | 1.84666 / 23.8 | element 1 |
| 2 | 5.577 | 0.83 | 1.603112 / 60.7 | element 2 |
| 3 | -32.735 | 0.03 | air |  |
| 4 | 4.708 | 0.47 | 1.712995 / 53.8 | element 3 |
| 5 | 11.383 | d5 | air |  |
| 6 | 5.936 | 0.1 | 1.882997 / 40.8 | element 4 |
| 7 | 1.263 | 0.48 | air |  |
| 8 | -3.161 | 0.1 | 1.882997 / 40.8 | element 5 |
| 9 | 9.936 | 0.12 | air |  |
| 10 | 3.118 | 0.42 | 1.84666 / 23.8 | element 6 |
| 11 | -3.664 | 0.05 | air |  |
| 12 | -2.699 | 0.1 | 1.772499 / 49.6 | element 7 |
| 13 | -15.296 | d13 | air |  |
| 14 | infinity | 0.33 | air | stop |
| 15 | 8.688 | 0.13 | 1.603112 / 60.7 | element 8 |
| 16 | 3.001 | 0.5 | air |  |
| 17 | 3.873 | 0.97 | 1.60342 / 38 | element 9 |
| 18 | -2.062 | 0.15 | 1.834807 / 42.7 | element 10 |
| 19 | -5.553 | d19 | air |  |
| 20 | -4.663 | 0.33 | 1.51633 / 64.2 | element 11 |
| 21 | -2.972 | 0.03 | air |  |
| 22 | 7.814 | 0.15 | 1.84666 / 23.8 | element 12 |
| 23 | 2.629 | 0.75 | 1.48749 / 70.2 | element 13 |
| 24 | -10.796 | 0.03 | air |  |
| 25 | 3.525 | 0.5 | 1.51633 / 64.2 | element 14 |
| 26 | -23.335 | 0.67 | air |  |
| 27 | infinity | 0.42 | 1.51633 / 64.2 |  |
| 28 | infinity | 4 | 1.60342 / 38 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 4.89 | mm | 0.0196 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.051 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 4.92165), `f_3`
  (calculated 10.0577). The patent means something else, or the number was misread.
