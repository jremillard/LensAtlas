# Zoom lens, 14 elements, 1 to 5.52 mm, f/1.25 to 1.75

- lens: US4763998A/example-5
- source: US4763998A
- example: Example 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.52
- f_number: 1.25 to 1.75
- half_field_deg: 25.8 to 5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 14 elements with
spherical surfaces only. The focal length is 1 to 5.52 mm at f/1.25 to 1.75, with a half field of
25.8 to 5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.25 | 25.8 | 0.1332 | 2.2157 | 2.6044 | 0.4587 | 0.572947 |
| 2 | 2.28 | not given | not given | 1.3404 | 1.0085 | 1.7049 | 1.3582 | 0.572957 |
| 3 | 5.52 | 1.75 | 5 | 2.1372 | 0.2117 | 0.3175 | 2.7457 | 0.576702 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.4632 | 0.2173 | 1.80518 / 25.4 | element 1 |
| 2 | 3.9788 | 0.6941 | 1.60311 / 60.7 | element 2 |
| 3 | -11.083 | 0.0181 | air |  |
| 4 | 3.0476 | 0.3863 | 1.6968 / 55.5 | element 3 |
| 5 | 4.4949 | d5 | air |  |
| 6 | -101.0634 | 0.1207 | 1.7725 / 49.6 | element 4 |
| 7 | 1.9551 | 0.3564 | air |  |
| 8 | -2.8723 | 0.1207 | 1.697 / 48.5 | element 5 |
| 9 | 2.1208 | 0.3803 | 1.84666 / 23.9 | element 6 |
| 10 | -25.1832 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 23.1783 | 0.4467 | 1.7725 / 49.6 | element 7 |
| 13 | -4.0743 | 0.0181 | air |  |
| 14 | 3.6035 | 0.6157 | 1.697 / 48.5 | element 8 |
| 15 | -3.6749 | 0.1207 | 1.84666 / 23.9 | element 9 |
| 16 | 9.6393 | d16 | air |  |
| 17 | -2.0868 | 0.1207 | 1.6968 / 55.5 | element 10 |
| 18 | -7.081 | 0.6045 | air |  |
| 19 | 3.6021 | 0.6036 | 1.8061 / 40.9 | element 11 |
| 20 | -8.6183 | 0.0181 | air |  |
| 21 | 3.6281 | 0.1207 | 1.84666 / 23.9 | element 12 |
| 22 | 1.7616 | 0.3234 | air |  |
| 23 | 6.6746 | 0.3863 | 1.56384 / 60.7 | element 13 |
| 24 | -3.7392 | 0.0181 | air |  |
| 25 | 2.4395 | 0.4225 | 1.60311 / 60.7 | element 14 |
| 26 | -132.8169 | 0.3622 | air |  |
| 27 | infinity | 0.664 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 2.28 | mm | 0.00912 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 5.52 | mm | 0.0221 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 5.48743). The
  patent means something else, or the number was misread.
