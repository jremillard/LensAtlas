# Zoom lens, 11 elements, 6.18 to 116.4 mm, f/2.8 to 3.2

- lens: US5218475A/attachment-with-master-lens
- source: US5218475A
- example: Attachment with master lens in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.18 to 116.4
- f_number: 2.8 to 3.2
- half_field_deg: 34.55 to 1.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Attachment lens system". It has 11
elements with spherical surfaces only. The focal length is 6.18 to 116.4 mm at f/2.8 to 3.2, with a
half field of 34.55 to 1.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 6.18 | 2.8 | 34.55 | 1.4 | 30.989 | 22.173 | 17.07753 |
| 2 | 26.8 | not given | not given | 20.233 | 12.156 | 11.743 | 27.50727 |
| 3 | 116.4 | 3.2 | 1.95 | 29.989 | 2.4 | 17.035 | 22.21746 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.4367 | 1.4 | 1.80518 / 25.43 | element 1 |
| 2 | 29.6084 | 0.4 | air |  |
| 3 | 30.1538 | 8.6 | 1.60311 / 60.7 | element 2 |
| 4 | 1058.1793 | 0.2 | air |  |
| 5 | 27.1343 | 5.2 | 1.497 / 81.61 | element 3 |
| 6 | 74.7297 | d6 | air |  |
| 7 | 163.2634 | 1 | 1.7859 / 44.18 | element 4 |
| 8 | 7.4338 | 3.8 | air |  |
| 9 | -18.2307 | 1 | 1.6516 / 58.52 | element 5 |
| 10 | 8.1857 | 4 | 1.80518 / 25.43 | element 6 |
| 11 | 42.1155 | d11 | air |  |
| 12 | infinity | 1.2 | air | stop |
| 13 | 30.9708 | 2.6 | 1.60311 / 60.7 | element 7 |
| 14 | -21.4345 | 1 | air |  |
| 15 | -15.4357 | 1.2 | 1.80518 / 25.43 | element 8 |
| 16 | -22.5564 | d16 | air |  |
| 17 | -35.2138 | 2.4 | 1.60311 / 60.7 | element 9 |
| 18 | -19.9338 | 0.2 | air |  |
| 19 | 20.6973 | 5.4 | 1.53172 / 48.9 | element 10 |
| 20 | -15.2692 | 1.2 | 1.80518 / 25.43 | element 11 |
| 21 | -67.7718 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.18 | mm | 0.0247 | printed | Attachment with master lens in text.md |
| f_2 | focal length | position 2 | 26.8 | mm | 0.107 | printed | Attachment with master lens in text.md |
| f_3 | focal length | position 3 | 116.4 | mm | 0.466 | printed | Attachment with master lens in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The attachment (surfaces 1 to 11) takes the place of the front unit of the master lens. Behind the
  stop follow surfaces 6 to 15 of the master lens in the second table. The space behind surface 16
  is the d10 of the master lens, called D3 in the table. With this arrangement all three printed
  focal lengths follow within 0.01 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
