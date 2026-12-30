# Zoom lens, 7 elements, 36 to 68 mm, f/3.6 to 6.9

- lens: US4906077A/example-5
- source: US4906077A
- example: Example 5 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.6 to 6.9
- half_field_deg: 30.6 to 17.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system for use in a
compact camera". It has 7 elements with spherical surfaces only. The focal length is 36 to 68 mm at
f/3.6 to 6.9, with a half field of 30.6 to 17.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 |
|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 30.6 | 11.73 | 9.61 |
| 2 | 50 | 5.1 | 23.5 | 6.81 | 23.57 |
| 3 | 68 | 6.9 | 17.8 | 3.461 | 41.53 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.738 | 1.956 | 1.7495 / 35.3 | element 1 |
| 2 | 24.516 | 2.369 | air |  |
| 3 | -19.778 | 7.6 | 1.80518 / 25.4 | element 2 |
| 4 | -30.516 | 2.649 | air |  |
| 5 | 31.746 | 4.19 | 1.58267 / 46.4 | element 3 |
| 6 | -9.865 | 1.3 | 1.80518 / 25.4 | element 4 |
| 7 | -18.829 | d7 | air |  |
| 8 | -39.803 | 3.372 | 1.80518 / 25.4 | element 5 |
| 9 | -14.875 | 1.22 | air |  |
| 10 | -14.417 | 1.35 | 1.834 / 37.2 | element 6 |
| 11 | -35.666 | 2.434 | air |  |
| 12 | -14.576 | 1.4 | 1.834 / 37.2 | element 7 |
| 13 | -55.903 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.61 | mm | 0.216 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.57 | mm | 0.3 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.53 | mm | 0.408 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text only says that in zoom lenses of this kind the first lens group includes the
  diaphragm. Behind that group is a guess; the image is sharp over the field with it.
- The text prints the number of surface 9 as 0.
- The table was read by an AI from the text of the patent and traced before it was taken.
