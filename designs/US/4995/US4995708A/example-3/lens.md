# Zoom lens, 15 elements, 1 to 5.555 mm, f/1.6 to 2.4

- lens: US4995708A/example-3
- source: US4995708A
- example: Numerical Example 3 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.555
- f_number: 1.6 to 2.4
- half_field_deg: 23.4 to 4.46
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Photographic lens free from forming of ghost
image". It has 15 elements with spherical surfaces only. The focal length is 1 to 5.555 mm at f/1.6
to 2.4, with a half field of 23.4 to 4.46 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.6 | 23.4 | 0.0886 | 1.5403 | 0.2327 | 1.097955 |
| 2 | 2.449 | not given | not given | 1.0061 | 0.4061 | 0.4493 | 1.098023 |
| 3 | 5.555 | 2.4 | 4.46 | 1.5098 | 0.2585 | 0.0933 | 1.097748 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.9285 | 0.1102 | 1.80518 / 25.4 | element 1 |
| 2 | 2.3912 | 0.4937 | 1.51633 / 64.1 | element 2 |
| 3 | -10.2158 | 0.0118 | air |  |
| 4 | 2.1242 | 0.3622 | 1.60311 / 60.7 | element 3 |
| 5 | 11.9622 | d5 | air |  |
| 6 | 5.575 | 0.063 | 1.6968 / 55.5 | element 4 |
| 7 | 0.9192 | 0.272 | air |  |
| 8 | -1.1843 | 0.063 | 1.6968 / 55.5 | element 5 |
| 9 | 1.1848 | 0.2283 | 1.84666 / 23.9 | element 6 |
| 10 | 10.6925 | d10 | air |  |
| 11 | -2.175 | 0.0787 | 1.713 / 53.8 | element 7 |
| 12 | -40.2989 | d12 | air |  |
| 13 | 9.2253 | 0.3543 | 1.6968 / 55.5 | element 8 |
| 14 | -1.7144 | 0.0787 | air |  |
| 15 | infinity | 0.148 | air | stop |
| 16 | 3.9338 | 0.2677 | 1.51633 / 64.1 | element 9 |
| 17 | -5.034 | 0.1655 | air |  |
| 18 | -1.5193 | 0.0866 | 1.84666 / 23.9 | element 10 |
| 19 | -2.8503 | 0.0118 | air |  |
| 20 | 1.5818 | 0.3622 | 1.60311 / 60.7 | element 11 |
| 21 | -119.7903 | 0.7245 | air |  |
| 22 | -4.6473 | 0.063 | 1.834 / 37.2 | element 12 |
| 23 | 1.4265 | 0.0899 | air |  |
| 24 | 3.9768 | 0.2913 | 1.51633 / 64.1 | element 13 |
| 25 | -1.3449 | 0.0118 | air |  |
| 26 | 1.9192 | 0.252 | 1.51742 / 52.4 | element 14 |
| 27 | -1568.5503 | 0.315 | air |  |
| 28 | infinity | 0.315 | 1.51633 / 64.1 | element 15 |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical Example 3 in text.md |
| f_2 | focal length | position 2 | 2.449 | mm | 0.0098 | printed | Numerical Example 3 in text.md |
| f_3 | focal length | position 3 | 5.555 | mm | 0.0222 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is for a shortest focal length of 1.
- Surfaces 28 and 29 are a glass block in front of the image.
- The F-number range is printed as "1:1.6 - 24"; it is 1.6 to 2.4.
- The text prints D5 = 0.0860 for the short end. It is 0.0886 as in example 1 (two digits
  exchanged): then the focal length is 1.0000 instead of 0.9987 and the image stays in place.
- The table was read by an AI from the text of the patent and traced before it was taken.
