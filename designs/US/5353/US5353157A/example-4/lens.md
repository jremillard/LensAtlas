# Zoom lens, 11 elements, 1 to 7.73 mm, f/1.85 to 2.81

- lens: US5353157A/example-4
- source: US5353157A
- example: Example 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.73
- f_number: 1.85 to 2.81
- half_field_deg: 23.95 to 3.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focusing zoom lens". It has 11 elements
with spherical surfaces only. The focal length is 1 to 7.73 mm at f/1.85 to 2.81, with a half field
of 23.95 to 3.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 23.95 | 0.21 | 2.93 | 1.49 | 1.096774 |
| 2 | 2.01 | not given | not given | 1.25 | 1.89 | 1.19 | 1.401414 |
| 3 | 7.73 | 2.81 | 3.3 | 2.51 | 0.63 | 1.8 | 0.8026517 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.1576 | 0.1667 | 1.80518 / 25.4 | element 1 |
| 2 | 3.3137 | 0.75 | 1.51633 / 64.1 | element 2 |
| 3 | -7.6997 | 0.0278 | air |  |
| 4 | 2.4969 | 0.4028 | 1.60311 / 60.7 | element 3 |
| 5 | 6.0283 | d5 | air |  |
| 6 | 20.6889 | 0.1111 | 1.6968 / 55.5 | element 4 |
| 7 | 1.0619 | 0.5365 | air |  |
| 8 | -1.4844 | 0.0972 | 1.6968 / 55.5 | element 5 |
| 9 | 1.4844 | 0.3889 | 1.84666 / 23.9 | element 6 |
| 10 | -10.9709 | d10 | air |  |
| 11 | infinity | 0.2778 | air | stop |
| 12 | 3.1915 | 0.375 | 1.65844 / 50.9 | element 7 |
| 13 | -4.1837 | 0.0892 | air |  |
| 14 | -2.2205 | 0.1111 | 1.80518 / 25.4 | element 8 |
| 15 | -3.1754 | d15 | air |  |
| 16 | 3.8793 | 0.1111 | 1.84666 / 23.9 | element 9 |
| 17 | 1.5979 | 0.4167 | 1.51633 / 64.1 | element 10 |
| 18 | -4.1745 | 0.0208 | air |  |
| 19 | 2.4664 | 0.2778 | 1.51633 / 64.1 | element 11 |
| 20 | 12.282 | 0.6944 | air |  |
| 21 | infinity | 0.8333 | 1.51633 / 64.1 | filter or cover plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 2.01 | mm | 0.00804 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 7.73 | mm | 0.0309 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the index 1.69680 of the lens between surfaces 8 and 9 one line too early. The
  spaces are printed with two decimals for a focal length of 1, so the calculated focal lengths
  differ from the printed ones by up to 0.6 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
