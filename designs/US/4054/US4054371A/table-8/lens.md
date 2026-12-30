# Zoom lens, 12 elements, 27.58 to 55.16 mm, f/4.5

- lens: US4054371A/table-8
- source: US4054371A
- example: Table 8 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 27.58 to 55.16
- f_number: 4.5
- half_field_deg: 11 to 21.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact varifocal lens system
capable of macrophotography". It has 12 elements with spherical surfaces only. The focal length is
27.58 to 55.16 mm at f/4.5, with a half field of 11 to 21.3 degrees. The table gives 2 positions.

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

| position | focal length | half field (deg) | d4 | d11 | d14 | d21 |
|---|---|---|---|---|---|---|
| 1 | 55.16 | 11 | 1.883 | 20.201 | 7.924 | 31.5302 |
| 2 | 27.58 | 21.3 | 21.883 | 0.201 | 7.924 | 31.52948 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -603.246 | 1 | 1.48749 / 70.1 | element 1 |
| 2 | 511.065 | 3.41 | air |  |
| 3 | -60.631 | 1 | 1.48749 / 70.1 | element 2 |
| 4 | 38.04 | d4 | air |  |
| 5 | 49.976 | 4.392 | 1.62041 / 60.29 | element 3 |
| 6 | -28.891 | 1 | 1.80518 / 25.41 | element 4 |
| 7 | -48.422 | 0.1 | air |  |
| 8 | 41.362 | 3.011 | 1.6779 / 55.38 | element 5 |
| 9 | -78.774 | 0.1 | air |  |
| 10 | -101.821 | 1 | 1.6 / 64.38 | element 6 |
| 11 | 101.821 | d11 | air |  |
| 12 | -51.947 | 1 | 1.5168 / 64.04 | element 7 |
| 13 | 29.913 | 1 | 1.80518 / 25.41 | element 8 |
| 14 | 35.461 | d14 | air |  |
| 15 | 21.568 | 1.7 | 1.71736 / 29.38 | element 9 |
| 16 | -104.537 | 4.7 | air |  |
| 17 | -18.935 | 1 | 1.74 / 28.28 | element 10 |
| 18 | 24.78 | 1 | air |  |
| 19 | 113.116 | 1 | 1.80518 / 25.41 | element 11 |
| 20 | 33.196 | 4 | 1.6935 / 53.39 | element 12 |
| 21 | -15.46 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 55.16 | mm | 0.221 | printed | Table 8 in text.md |
| f_2 | focal length | position 2 | 27.58 | mm | 0.11 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space d9 is printed as 2.667, with the mark for the close-up position. It is the distance
  between the principal planes in table 4 (E_2a), not the air space. Used: 0.1. With it both focal
  lengths are the printed ones to four digits and the image stays in the same place.
- The space d14 stays the same at both ends; in between the lenses G7 and G8 move so that the
  picture stays sharp. The patent gives no middle position.
- The table was read by an AI from the text of the patent and traced before it was taken.
