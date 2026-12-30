# Zoom lens for a compact camera, 10 elements, 38.7923 to 110.516 mm, f/3.7 to 8.2

- lens: US5666229A/embodiment-20
- source: US5666229A
- example: Embodiment 20, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 38.7923 to 110.516
- f_number: 3.7 to 8.2
- half_field_deg: 29.8 to 10.8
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
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d10 | d13 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.7923 | 3.7 | 29.8 | 2.6847 | 5.9634 | 1.2558 | 14.0707 | 9.4356 |
| 2 | 110.5161 | 8.2 | 10.8 | 15.2484 | 1.507 | 5.7123 | 1.507 | 52.51 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.001 | 3.893 | 1.51860 / 69.98 | element 1 |
| 2 | -37.921 | 1.507 | 1.86074 / 23.01 | element 2 |
| 3 | -66.6463 | d3 | air |  |
| 4 | -23.2066 | 1.256 | 1.77279 / 49.45 | element 3 |
| 5 | 32.9037 | 0.879 | air |  |
| 6 | 25.9209 | 1.884 | 1.86074 / 23.01 | element 4 |
| 7 | 175.3307 | d7 | air |  |
| 8 | infinity | 1.884 | air | stop |
| 9 | 60.9239 | 1.758 | 1.51860 / 69.98 | element 5 |
| 10 | -39.3372 | d10 | air |  |
| 11 | 42.3682 | 3.265 | 1.51860 / 69.98 | element 6 |
| 12 | -12.5805 | 1.507 | 1.80518 / 25.35 | element 7 |
| 13 | -24.5112 | d13 | air |  |
| 14 | -158.5445 | 2.888 | 1.80518 / 25.35 | element 8 |
| 15 | -26.567 | 1.322 | air |  |
| 16 | -37.6133 | 1.381 | 1.84042 / 43.35 | element 9 |
| 17 | -302.2108 | 4.078 | air |  |
| 18 | -14.9555 | 1.507 | 1.77279 / 49.45 | element 10 |
| 19 | -191.2889 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.7923 | mm | 0.1552 | printed | Table 20 in text.md |
| f_2 | focal length | position 2 | 110.5161 | mm | 0.4421 | printed | Table 20 in text.md |
| bf_1 | back focal distance | position 1 | 9.4356 | mm | 0.05 | printed | Table 20 in text.md |
| bf_2 | back focal distance | position 2 | 52.51 | mm | 0.131 | printed | Table 20 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints -12.5005 for the radius of surface 12. It is -12.5805: with it all printed focal
  lengths and image distances follow to three or four digits, and so does the printed relation
  between the third and the fourth group (0.017).
- The table was read by an AI from the text of the patent and traced before it was taken.
