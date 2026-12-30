# Zoom lens for a compact camera, 10 elements, 38.7915 to 110.49 mm, f/3.9 to 8.2

- lens: US5666229A/embodiment-17
- source: US5666229A
- example: Embodiment 17, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 38.7915 to 110.49
- f_number: 3.9 to 8.2
- half_field_deg: 29.2 to 10.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon for a compact 35 mm camera with five moving groups of positive, negative,
positive, positive and negative power. 10 elements, all surfaces spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d9 | d13 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.7915 | 3.9 | 29.2 | 2.6847 | 5.9634 | 1.2558 | 14.0707 | 9.3281 |
| 2 | 110.4902 | 8.2 | 10.8 | 15.2484 | 1.507 | 5.7123 | 1.507 | 52.484 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.46 | 3.893 | 1.51860 / 69.98 | element 1 |
| 2 | -38.4022 | 1.507 | 1.86074 / 23.01 | element 2 |
| 3 | -67.271 | d3 | air |  |
| 4 | -22.0553 | 1.256 | 1.77279 / 49.45 | element 3 |
| 5 | 33.7444 | 0.879 | air |  |
| 6 | 26.5267 | 1.884 | 1.86074 / 23.01 | element 4 |
| 7 | 177.2058 | d7 | air |  |
| 8 | 67.5377 | 1.758 | 1.51860 / 69.98 | element 5 |
| 9 | -34.0631 | d9 | air |  |
| 10 | infinity | 1.884 | air | stop |
| 11 | 40.6944 | 3.265 | 1.51860 / 69.98 | element 6 |
| 12 | -12.2981 | 1.507 | 1.80518 / 25.35 | element 7 |
| 13 | -24.0237 | d13 | air |  |
| 14 | -255.2574 | 2.888 | 1.80518 / 25.35 | element 8 |
| 15 | -27.2559 | 1.322 | air |  |
| 16 | -35.5307 | 1.381 | 1.84042 / 43.35 | element 9 |
| 17 | -237.2884 | 4.078 | air |  |
| 18 | -15.5029 | 1.507 | 1.77279 / 49.45 | element 10 |
| 19 | -294.6632 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.7915 | mm | 0.1552 | printed | Table 17 in text.md |
| f_2 | focal length | position 2 | 110.4902 | mm | 0.442 | printed | Table 17 in text.md |
| bf_1 | back focal distance | position 1 | 9.3281 | mm | 0.05 | printed | Table 17 in text.md |
| bf_2 | back focal distance | position 2 | 52.484 | mm | 0.131 | printed | Table 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints -36.4022 for the radius of surface 2. It is -38.4022: The patent prints values
  of its conditions, and from them follow the focal lengths of the lens groups. The first group must
  have 85.2 mm, as printed it would have 88.8 mm. Then both focal lengths follow to four digits.
- The patent prints 52.9840 for the image distance of the second position. The table gives 52.488,
  so it is probably 52.4840.
- The table was read by an AI from the text of the patent and traced before it was taken.
