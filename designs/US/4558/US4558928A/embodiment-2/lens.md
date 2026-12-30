# Telephoto lens, 11 elements, 97.547 to 100 mm, f/1.8

- lens: US4558928A/embodiment-2
- source: US4558928A
- example: Embodiment 2 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 97.547 to 100
- f_number: 1.8
- half_field_deg: 6.85
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Olympus Optical Co., Ltd. from the patent "Focusing method for a telephoto lens
system". It has 11 elements with spherical surfaces only. The focal length is 97.547 to 100 mm at
f/1.8, with a half field of 6.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: 5.27 behind surface 14, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | d8 | d11 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | infinity | 1.8 | 10.19 | 3.04 | 17.92 | 31.8741 |
| 2 | 98.535 | 3000 | not given | 12.34 | 3.28 | 15.53 | 31.87754 |
| 3 | 97.547 | 1011 | not given | 16.74 | 4.36 | 10.05 | 31.88738 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.29 | 10.99 | 1.497 / 81.61 | element 1 |
| 2 | -257.523 | 0.19 | air |  |
| 3 | 48.023 | 7.05 | 1.617 / 62.79 | element 2 |
| 4 | 184.055 | 2.95 | air |  |
| 5 | -425.917 | 2.82 | 1.65412 / 39.7 | element 3 |
| 6 | 31.502 | 2.85 | air |  |
| 7 | 38.755 | 6.43 | 1.497 / 81.61 | element 4 |
| 8 | 396.639 | d8 | air |  |
| 9 | -89.189 | 3.67 | 1.734 / 51.49 | element 5 |
| 10 | -53.471 | 2.04 | 1.4645 / 65.94 | element 6 |
| 11 | 85.186 | d11 | air |  |
| 12 | 304.044 | 4.12 | 1.68893 / 31.08 | element 7 |
| 13 | -51.869 | 1.65 | 1.52682 / 51.12 | element 8 |
| 14 | 29.373 | d14 | air |  |
| 15 | 69.887 | 4.44 | 1.788 / 47.43 | element 9 |
| 16 | -43.89 | 1.2 | air |  |
| 17 | -42.811 | 1.39 | 1.61293 / 37 | element 10 |
| 18 | 27.804 | 4.2 | 1.6779 / 55.33 | element 11 |
| 19 | -355.714 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 2 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two parts of the middle group move by different amounts to focus on near objects. The film stays
  in place: calculated object distances for a fixed film are 3003 and 1012, printed 3000 and 1011.
- The focal length is printed as 100. The table gives 98.17; the printed object distances agree
  within 0.1 %, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
