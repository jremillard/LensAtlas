# Zoom lens, 8 elements, 1 to 2.93 mm, f/2.85 to 5.15

- lens: US6934092B1/example-8
- source: US6934092B1
- example: Example 8, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.93
- f_number: 2.85 to 5.15
- half_field_deg: 32.95 to 12.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
the same". It has 8 elements with spherical surfaces only. The focal length is 1 to 2.93 mm at
f/2.85 to 5.15, with a half field of 32.95 to 12.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.85 | 32.95 | 2.98 | 1.63 | 0.53 | 0.337598 |
| 2 | 1.97 | not given | not given | 0.87 | 0.77 | 1.25 | 0.337559 |
| 3 | 2.93 | 5.15 | 12.45 | 0.45 | 0.18 | 1.97 | 0.33681 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.653 | 0.4 | 1.84666 / 23.8 | element 1 |
| 2 | -15.662 | 0.08 | air |  |
| 3 | 7.326 | 0.26 | 1.772499 / 49.6 | element 2 |
| 4 | 1.845 | 0.31 | air |  |
| 5 | 3.025 | 0.21 | 1.693501 / 53.2 | element 3 |
| 6 | 1.319 | 0.42 | air |  |
| 7 | 1.521 | 0.4 | 1.625882 / 35.7 | element 4 |
| 8 | 2.364 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 2.473 | 0.48 | 1.583126 / 59.4 | element 5 |
| 11 | -4.671 | 0.05 | air |  |
| 12 | 1.189 | 0.48 | 1.658441 / 50.9 | element 6 |
| 13 | 2.602 | 0.19 | air |  |
| 14 | -9.676 | 0.26 | 1.84666 / 23.8 | element 7 |
| 15 | 0.993 | 0.15 | air |  |
| 16 | 2.436 | 0.4 | 1.834 / 37.2 | element 8 |
| 17 | -3.761 | d17 | air |  |
| 18 | infinity | 0.82 | 1.51633 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 1.97 | mm | 0.00788 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 2.93 | mm | 0.0117 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 1.95889). The
  patent means something else, or the number was misread.
