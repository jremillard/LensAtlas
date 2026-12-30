# Zoom lens, 11 elements, 27.58 to 55.16 mm, f/4.5

- lens: US4054371A/table-7
- source: US4054371A
- example: Table 7 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 27.58 to 55.16
- f_number: 4.5
- half_field_deg: 11 to 21.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact varifocal lens system
capable of macrophotography". It has 11 elements with spherical surfaces only. The focal length is
27.58 to 55.16 mm at f/4.5, with a half field of 11 to 21.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d6 | d11 | d13 | d21 |
|---|---|---|---|---|---|---|
| 1 | 55.16 | 11 | 0.553 | 22.417 | 3.697 | 31.8633 |
| 2 | 27.58 | 21.2 | 20.553 | 2.412 | 3.697 | 31.86612 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.31 | 1.2 | 1.62588 / 35.7 | element 1 |
| 2 | 104.653 | 2.286 | air |  |
| 3 | -48.675 | 1 | 1.48749 / 70.1 | element 2 |
| 4 | 69.259 | 0.887 | air |  |
| 5 | 366.939 | 1 | 1.48749 / 70.1 | element 3 |
| 6 | 65.182 | d6 | air |  |
| 7 | 61.071 | 4.6 | 1.62041 / 60.29 | element 4 |
| 8 | -30.472 | 1 | 1.80518 / 25.41 | element 5 |
| 9 | -50.545 | 0.101 | air |  |
| 10 | 55.966 | 2.5 | 1.6779 / 55.38 | element 6 |
| 11 | -158.229 | d11 | air |  |
| 12 | -40.636 | 1 | 1.48749 / 70.1 | element 7 |
| 13 | 44.246 | d13 | air |  |
| 14 | infinity | 7.85 | 1.67003 / 70.1 | element 8 |
| 15 | infinity | 0.1 | air |  |
| 16 | 24.165 | 1.7 | 1.72124 / 38.04 | element 9 |
| 17 | -68.689 | 4.7 | air |  |
| 18 | -16.716 | 1 | 1.74 / 28.28 | element 10 |
| 19 | 28.721 | 1.8 | air |  |
| 20 | 1181.68 | 2.466 | 1.6935 / 53.39 | element 11 |
| 21 | -14.278 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 55.16 | mm | 0.221 | printed | Table 7 in text.md |
| f_2 | focal length | position 2 | 27.58 | mm | 0.11 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space d13 stays the same at both ends; in between the lens G7 moves so that the picture stays
  sharp. The patent gives no middle position.
- Surfaces 14 and 15 are a prism, given as a glass block.
- For close-up pictures at the wide-angle end the lens G7 moves 3 mm towards the image and the
  second group 10 mm towards the object. The magnification is then 0.14.
- The Abbe number of the prism is printed as 70.1. Table 6 of the patent has 47.15 for the same
  index 1.67003, which is probably right. 70.1 is kept here.
- The table was read by an AI from the text of the patent and traced before it was taken.
