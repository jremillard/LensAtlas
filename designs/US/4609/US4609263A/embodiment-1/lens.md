# Telephoto lens, 9 elements, 97.67 to 100 mm, f/2

- lens: US4609263A/embodiment-1
- source: US4609263A
- example: Embodiment 1 in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 97.67 to 100
- f_number: 2
- half_field_deg: 6.85
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Olympus Optical Co., Ltd. from the patent "Telephoto lens system having an
improved focusing arrangement". It has 9 elements with spherical surfaces only. The focal length is
97.67 to 100 mm at f/2, with a half field of 6.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: 4.55 behind surface 10, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d8 | d11 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | infinity | 2 | 6.85 | 18.1 | 28.04 | 31.58844 |
| 2 | 99.58 | 3060 | not given | not given | 20.07 | 24.24 | 33.4155 |
| 3 | 97.67 | 1060 | not given | not given | 23.83 | 16.61 | 37.11312 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.137 | 10 | 1.497 / 81.61 | element 1 |
| 2 | -349.044 | 0.094 | air |  |
| 3 | 46.911 | 6.54 | 1.617 / 62.79 | element 2 |
| 4 | 157.291 | 2.9 | air |  |
| 5 | -1163.011 | 2.86 | 1.65412 / 39.7 | element 3 |
| 6 | 32.019 | 2.83 | air |  |
| 7 | 38.354 | 5.56 | 1.497 / 81.61 | element 4 |
| 8 | 100.488 | d8 | air |  |
| 9 | 468.523 | 4.33 | 1.72151 / 29.24 | element 5 |
| 10 | -51.635 | 1.67 | 1.52682 / 51.12 | element 6 |
| 11 | 27.53 | d11 | air |  |
| 12 | 52.521 | 4.06 | 1.788 / 47.43 | element 7 |
| 13 | -44.409 | 1.58 | air |  |
| 14 | -39.585 | 1.39 | 1.60342 / 38.01 | element 8 |
| 15 | 19.976 | 3.89 | 1.6779 / 55.33 | element 9 |
| 16 | 128.936 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Embodiment 1 in text.md |
| f_middle | focal length of surfaces 9 to 11 |  | -73.206 | mm | 0.003 | printed | phi_2 of embodiment 1 in text.md |
| f_rear | focal length of surfaces 12 to 16 |  | 58.617 | mm | 0.003 | printed | phi_3 of embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focusing moves the middle and the rear group. Table 1 of the patent prints the spaces for objects
  at 3.06 m and 1.06 m; these are taken as distances from the first surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
