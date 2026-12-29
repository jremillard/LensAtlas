# Zoom lens, 15 elements, 1 to 19.73 mm, f/1.85 to 3.59

- lens: US5847882A/example-7
- source: US5847882A
- example: Example 7, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 19.73
- f_number: 1.85 to 3.59
- half_field_deg: 31.3 to 1.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focusing zoom lens". It has 15 elements
with spherical surfaces only. The focal length is 1 to 19.73 mm at f/1.85 to 3.59, with a half field
of 31.3 to 1.75 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 31.3 | 0.22 | 6.54 | 0.49 | 2.4 | 1.773378 |
| 2 | 7.27 | not given | not given | 4.81 | 1.96 | 1.99 | 0.9 | 1.748588 |
| 3 | 19.73 | 3.59 | 1.75 | 6.1 | 0.66 | 0.96 | 1.92 | 1.790278 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.356 | 0.3 | 1.846659 / 23.8 | element 1 |
| 2 | 6.662 | 1.03 | 1.603112 / 60.7 | element 2 |
| 3 | -54.071 | 0.05 | air |  |
| 4 | 5.947 | 0.75 | 1.696797 / 55.5 | element 3 |
| 5 | 16.445 | d5 | air |  |
| 6 | 50.069 | 0.15 | 1.882997 / 40.8 | element 4 |
| 7 | 1.413 | 0.55 | air |  |
| 8 | -3.031 | 0.15 | 1.804 / 46.6 | element 5 |
| 9 | 5.669 | 0.23 | air |  |
| 10 | 4.087 | 0.5 | 1.846659 / 23.8 | element 6 |
| 11 | -5.071 | 0.05 | air |  |
| 12 | -6.109 | 0.2 | 1.772499 / 49.6 | element 7 |
| 13 | 439.693 | d13 | air |  |
| 14 | infinity | 0.48 | air | stop |
| 15 | 33.345 | 0.72 | 1.583126 / 59.4 | element 8 |
| 16 | -3.95 | 0.04 | air |  |
| 17 | 4.765 | 0.99 | 1.696797 / 55.5 | element 9 |
| 18 | -2.817 | 0.2 | 1.846659 / 23.8 | element 10 |
| 19 | -12.811 | d19 | air |  |
| 20 | -4.773 | 0.17 | 1.712995 / 53.8 | element 11 |
| 21 | 2.392 | 0.45 | 1.846659 / 23.8 | element 12 |
| 22 | 4.652 | d22 | air |  |
| 23 | 16.777 | 0.74 | 1.583126 / 59.4 | element 13 |
| 24 | -4.722 | 0.05 | air |  |
| 25 | 10.243 | 0.17 | 1.805181 / 25.4 | element 14 |
| 26 | 2.56 | 0.09 | air |  |
| 27 | 3.559 | 0.74 | 1.696797 / 55.5 | element 15 |
| 28 | -4.763 | 0.5 | air |  |
| 29 | infinity | 1.08 | 1.51633 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 7.27 | mm | 0.0291 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 19.73 | mm | 0.0789 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 19.589). The
  patent means something else, or the number was misread.
