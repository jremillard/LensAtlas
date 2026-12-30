# Telescope objective with camera attachment, 1000 mm, f/12.5, embodiment 1

- lens: US6690518B2/embodiment-1
- source: US6690518B2
- example: Embodiment 1 in text.md
- type: telescope lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -999.88
- f_number: 12.5
- half_field_deg: 1.2
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope lens by Pentax Corporation from the patent "Camera-attachment lens system". It has 10
elements with spherical surfaces only. The focal length is -999.88 mm at f/12.5, with a half field
of 1.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 178.4 | 16.7 | 1.497 / 81.6 | element 1 |
| 2 | -198.4 | 2.4 | air |  |
| 3 | -198.4 | 6 | 1.67003 / 47.3 | element 2 |
| 4 | -1583.3 | 218.8 | air |  |
| 5 | -171.7 | 2.6 | 1.5168 / 64.2 | element 3 |
| 6 | -243.9 | 78 | air |  |
| 7 | infinity | 47.6 | 1.5168 / 64.2 | element 4 |
| 8 | infinity | 7 | air |  |
| 9 | infinity | 53.6 | 1.5168 / 64.2 | element 5 |
| 10 | infinity | 69.93 | air |  |
| 11 | 25.064 | 5.5 | 1.6968 / 55.5 | element 6 |
| 12 | -217.2 | 17.91 | air |  |
| 13 | 10.2 | 2.97 | 1.51633 / 64.1 | element 7 |
| 14 | 10.93 | 8.31 | air |  |
| 15 | -6.515 | 2.75 | 1.801 / 35 | element 8 |
| 16 | 17.16 | 5.23 | 1.6968 / 55.5 | element 9 |
| 17 | -11.551 | 1.76 | air |  |
| 18 | -145.294 | 2.51 | 1.7725 / 49.6 | element 10 |
| 19 | -18.66 | 104.23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface |  | 104.23 | mm | 0.1 | printed | Embodiment 1 in text.md |
| fo | focal length of surfaces 1 to 10 | without the attachment | 500.02 | mm | 0.5 | printed | table 1 in text.md |
| fa | focal length of surfaces 11 to 19 | the attachment alone | 62.12 | mm | 0.1 | printed | table 1 in text.md |
| m | focal length of the whole lens divided by that of surfaces 1 to 10 |  | -2 |  | 0.01 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first ten surfaces are the telescope objective with its two prisms, unfolded; surfaces 11 to
  19 are the camera attachment, a relay that turns the image upright (magnification -2.0).
- The table was read by an AI from the text of the patent and traced before it was taken.
