# Zoom lens, 11 elements, 1 to 2.91 mm, f/2.5 to 2.64

- lens: US6104547A/example-1
- source: US6104547A
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.91
- f_number: 2.5 to 2.64
- half_field_deg: 30.8 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 11 elements with spherical surfaces only. The focal length is 1 to 2.91 mm at f/2.5 to
2.64, with a half field of 30.8 to 11.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.5 | 30.8 | 0.19 | 2.68 | 0.77 | 0.43 | 0.595963 |
| 2 | 1.57 | not given | not given | 1.22 | 1.65 | 0.62 | 0.58 | 0.597273 |
| 3 | 2.91 | 2.64 | 11.6 | 2.34 | 0.53 | 0.44 | 0.76 | 0.597287 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.953 | 0.24 | 1.84666 / 23.8 | element 1 |
| 2 | 5.578 | 0.78 | 1.603112 / 60.7 | element 2 |
| 3 | -104.382 | 0.04 | air |  |
| 4 | 4.326 | 0.48 | 1.696797 / 55.5 | element 3 |
| 5 | 9.404 | d5 | air |  |
| 6 | 5.786 | 0.15 | 1.804 / 46.6 | element 4 |
| 7 | 1.573 | 0.47 | air |  |
| 8 | -16.219 | 0.13 | 1.772499 / 49.6 | element 5 |
| 9 | 1.399 | 0.2 | air |  |
| 10 | 1.698 | 0.39 | 1.84666 / 23.8 | element 6 |
| 11 | 4.827 | d11 | air |  |
| 12 | infinity | 0.26 | air | stop |
| 13 | 81.118 | 0.19 | 1.743198 / 49.3 | element 7 |
| 14 | -4.514 | d14 | air |  |
| 15 | 1.345 | 0.47 | 1.804 / 46.6 | element 8 |
| 16 | -366.584 | 0.07 | air |  |
| 17 | -3.524 | 0.14 | 1.84666 / 23.8 | element 9 |
| 18 | 1.39 | 0.34 | air |  |
| 19 | -4.888 | 0.3 | 1.696797 / 55.5 | element 10 |
| 20 | -1.76 | 0.04 | air |  |
| 21 | 2.765 | 0.47 | 1.772499 / 49.6 | element 11 |
| 22 | -10.891 | d22 | air |  |
| 23 | infinity | 0.93 | 1.51633 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 1.57 | mm | 0.00628 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 2.91 | mm | 0.0116 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
