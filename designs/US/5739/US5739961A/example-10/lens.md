# Zoom lens, 13 elements, 1 to 12.64 mm, f/1.85 to 2.85

- lens: US5739961A/example-10
- source: US5739961A
- example: Example 10, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.64
- f_number: 1.85 to 2.85
- half_field_deg: 34.9 to 3.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 1 to 12.64 mm at f/1.85 to 2.85, with a half field of 34.9 to 3.15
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

| position | focal length | F-number | half field (deg) | d7 | d13 | d20 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 34.9 | 0.17 | 4.48 | 1.73 | 0.9076826 |
| 2 | 3.77 | not given | not given | 2.69 | 1.44 | 0.95 | 2.230232 |
| 3 | 12.64 | 2.85 | 3.15 | 4.37 | 0.28 | 1.92 | 0.7837196 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.354 | 0.26 | 1.84666 / 23.8 | element 1 |
| 2 | 5.376 | 1.23 | 1.51742 / 52.4 | element 2 |
| 3 | -12.734 | 0.04 | air |  |
| 4 | 15.398 | 0.65 | 1.60342 / 38 | element 3 |
| 5 | -18.466 | 0.04 | air |  |
| 6 | 4.777 | 0.87 | 1.60342 / 38 | element 4 |
| 7 | -977.699 | d7 | air |  |
| 8 | 6.447 | 0.17 | 1.7725 / 49.6 | element 5 |
| 9 | 1.112 | 0.62 | air |  |
| 10 | -2.134 | 0.15 | 1.6968 / 55.5 | element 6 |
| 11 | 2.771 | 0.04 | air |  |
| 12 | 2.435 | 0.44 | 1.84666 / 23.8 | element 7 |
| 13 | -16.915 | d13 | air |  |
| 14 | infinity | 0.33 | air | stop |
| 15 | 5.693 | 0.65 | 1.63854 / 55.4 | element 8 |
| 16 | -5.861 | 0.03 | air |  |
| 17 | 3.664 | 0.7 | 1.56732 / 42.8 | element 9 |
| 18 | -41.762 | 0.13 | air |  |
| 19 | -4.724 | 0.17 | 1.69895 / 30.1 | element 10 |
| 20 | 6.276 | d20 | air |  |
| 21 | 3.722 | 0.17 | 1.84666 / 23.8 | element 11 |
| 22 | 1.871 | 0.85 | 1.51633 / 64.2 | element 12 |
| 23 | -5.448 | 0.03 | air |  |
| 24 | 6.399 | 0.54 | 1.51633 / 64.2 | element 13 |
| 25 | -9.08 | 1.09 | air |  |
| 26 | infinity | 1.09 | 1.51633 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 3.77 | mm | 0.0151 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 12.64 | mm | 0.0506 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the printed 2w = 3.6 degrees of position 3 is probably a misprint for 6.3, as in the other
  examples.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 3.7495) and `f_3` (calculated 12.5211). The
  patent means something else, or the number was misread.
- Half field at position 3: this text prints 2ω = 3.6°. The twin patent US5754346A prints 6.3° for the
  same example, which fits the picture size of the other positions. 3.15 is used here.
