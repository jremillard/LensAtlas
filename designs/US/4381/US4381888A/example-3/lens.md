# Wide-angle lens, 13 elements, 1 mm, f/2.8

- lens: US4381888A/example-3
- source: US4381888A
- example: Example 3, in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 52
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Retrofocus type large aperture wide
angle objective". It has 13 elements with spherical surfaces only. The focal length is 1 mm at
f/2.8, with a half field of 52 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.0285 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 52.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9994 | 0.274 | 1.618 / 63.4 | element 1 |
| 2 | 3.6523 | 0.0057 | air |  |
| 3 | 1.3438 | 0.0742 | 1.8061 / 40.9 | element 2 |
| 4 | 0.6159 | 0.3006 | air |  |
| 5 | 1.6039 | 0.057 | 1.804 / 46.6 | element 3 |
| 6 | 0.6185 | 0.2083 | air |  |
| 7 | 6.5542 | 0.137 | 1.58913 / 61 | element 4 |
| 8 | -2.3202 | 0.057 | air |  |
| 9 | 5.1019 | 0.057 | 1.804 / 46.6 | element 5 |
| 10 | 0.7289 | 0.0808 | air |  |
| 11 | 1.1996 | 0.1712 | 1.80518 / 25.4 | element 6 |
| 12 | -1.7084 | 0.3835 | 1.48749 / 70.1 | element 7 |
| 13 | -0.7172 | 0.0855 | air |  |
| 14 | -5.0194 | 0.4167 | 1.58913 / 61.1 | element 8 |
| 15 | -0.659 | 0.057 | 1.7552 / 27.5 | element 9 |
| 16 | 24.433 | 0.0399 | air |  |
| 17 | -3.4649 | 0.1484 | 1.51633 / 64.1 | element 10 |
| 18 | -0.9369 | 0.0057 | air |  |
| 19 | -2.4527 | 0.057 | 1.883 / 40.8 | element 11 |
| 20 | 1.3232 | 0.4224 | 1.48749 / 70.1 | element 12 |
| 21 | -1.117 | 0.0057 | air |  |
| 22 | -67.2607 | 0.1884 | 1.804 / 46.6 | element 13 |
| 23 | -2.1609 | 2.103788 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the second and the third lens group. The middle of the
  space is taken.
