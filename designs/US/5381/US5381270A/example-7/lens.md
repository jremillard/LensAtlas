# Zoom lens, 8 elements, 36 to 68 mm, f/3.95 to 7.47

- lens: US5381270A/example-7
- source: US5381270A
- example: Example 7 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.95 to 7.47
- half_field_deg: 31 to 17.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Film Co., Ltd. from the patent "Compact zoom lens system". It has 8
elements with spherical surfaces only. The focal length is 36 to 68 mm at f/3.95 to 7.47, with a
half field of 31 to 17.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 1 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 36 | 3.95 | 31 | 9.33 | 10.19521 |
| 2 | 50 | not given | not given | 6.1 | 21.94365 |
| 3 | 68 | 7.47 | 17.65 | 3.9 | 37.05449 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.602 | 2.18 | 1.54814 / 45.82 | element 1 |
| 2 | 49.09 | 1.17 | air |  |
| 3 | -16.3 | 0.8 | 1.7725 / 49.62 | element 2 |
| 4 | -108.171 | 2.5 | air |  |
| 5 | -60.107 | 1.33 | 1.834 / 37.34 | element 3 |
| 6 | 15.553 | 3.14 | 1.56883 / 56.04 | element 4 |
| 7 | -14.462 | 0.2 | air |  |
| 8 | 18.165 | 2.84 | 1.48749 / 70.44 | element 5 |
| 9 | -27.248 | d9 | air |  |
| 10 | -51.931 | 2.74 | 1.68893 / 31.16 | element 6 |
| 11 | -15.739 | 1.33 | air |  |
| 12 | -17.561 | 1.2 | 1.7725 / 49.62 | element 7 |
| 13 | -188.918 | 3.52 | air |  |
| 14 | -10.894 | 1.3 | 1.7725 / 49.62 | element 8 |
| 15 | -31.861 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 7 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that in all the examples it is 1.0 mm behind the forward lens group.
- Misprint corrected: the radii of surfaces 10 and 13 are negative, -51.931 and -188.918. The text
  of the patent has lost both minus signs. Only with both do the printed focal lengths follow at all
  three positions, and the printed telephoto ratio of 0.96.
- The table was read by an AI from the text of the patent and traced before it was taken.
