# Zoom lens, 13 elements, 1 to 5.52 mm, f/1.25 to 1.75

- lens: US4854681A/example-3
- source: US4854681A
- example: Example 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.52
- f_number: 1.25 to 1.75
- half_field_deg: 23.05 to 4.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 13 elements with
spherical surfaces only. The focal length is 1 to 5.52 mm at f/1.25 to 1.75, with a half field of
23.05 to 4.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d13 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.25 | 23.05 | 0.108 | 2.625 | 0.168 | 1.128 | 0.7738962 |
| 2 | 2.39 | not given | not given | 1.722 | 1.011 | 1.077 | 0.219 | 0.7747826 |
| 3 | 5.52 | 1.75 | 4.4 | 2.36 | 0.373 | 0.168 | 1.128 | 0.7794644 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.49 | 0.17 | 1.80518 / 25.4 | element 1 |
| 2 | 3.589 | 0.691 | 1.62299 / 58.2 | element 2 |
| 3 | -24.626 | 0.016 | air |  |
| 4 | 3.999 | 0.425 | 1.6968 / 55.5 | element 3 |
| 5 | 32.462 | d5 | air |  |
| 6 | -11.112 | 0.302 | 1.84666 / 23.9 | element 4 |
| 7 | -1.92 | 0.106 | 1.60311 / 60.7 | element 5 |
| 8 | 1.616 | 0.236 | air |  |
| 9 | -1.678 | 0.106 | 1.7725 / 49.6 | element 6 |
| 10 | 28.879 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 6.278 | 0.425 | 1.51633 / 64.1 | element 7 |
| 13 | -3.678 | d13 | air |  |
| 14 | 5.954 | 0.319 | 1.744 / 44.7 | element 8 |
| 15 | -42.698 | 0.221 | air |  |
| 16 | -2.175 | 0.106 | 1.84666 / 23.9 | element 9 |
| 17 | -4.689 | 0.016 | air |  |
| 18 | 2.145 | 0.414 | 1.6968 / 55.5 | element 10 |
| 19 | 23.27 | 0.79 | air |  |
| 20 | 4.876 | 0.117 | 1.80518 / 25.4 | element 11 |
| 21 | 1.345 | 0.237 | air |  |
| 22 | -130.44 | 0.266 | 1.51633 / 64.1 | element 12 |
| 23 | -2.624 | 0.016 | air |  |
| 24 | 1.591 | 0.446 | 1.72 / 50.2 | element 13 |
| 25 | -15.083 | 0.212 | air |  |
| 26 | infinity | 0.585 | 1.51633 / 64.1 | filter or cover plate |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 2.39 | mm | 0.00956 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 5.52 | mm | 0.0221 | printed | Example 3 in text.md |
| f_g1 | focal length, surfaces 1 to 5 |  | 4.771 | mm | 0.0191 | printed | lens table of Example 3 in text.md |
| f_g2 | focal length, surfaces 6 to 10 |  | -1.17 | mm | 0.0047 | printed | lens table of Example 3 in text.md |
| f_g3 | focal length, surfaces 12 to 13 |  | 4.558 | mm | 0.0182 | printed | lens table of Example 3 in text.md |
| f_g4 | focal length, surfaces 14 to 27 |  | 2.337 | mm | 0.0093 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the space d13 at position 1 is 1.128, the
  patent text has 4.128. The sum of the spaces d11 and d13 is 1.296 at the other two positions. With
  1.128 it is the same here, and the printed focal length follows.
- The table was read by an AI from the text of the patent and traced before it was taken.
