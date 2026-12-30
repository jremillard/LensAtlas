# Zoom lens, 11 elements, 26.511 to 53.022 mm, f/4.5

- lens: US4054371A/table-5
- source: US4054371A
- example: Table 5 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 26.511 to 53.022
- f_number: 4.5
- half_field_deg: 11.4 to 22
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact varifocal lens system
capable of macrophotography". It has 11 elements with spherical surfaces only. The focal length is
26.511 to 53.022 mm at f/4.5, with a half field of 11.4 to 22 degrees. The table gives 2 positions.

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
| 1 | 53.022 | 11.4 | 0.493 | 22.987 | 3.834 | 33.73277 |
| 2 | 26.511 | 22 | 20.493 | 2.987 | 3.834 | 33.7335 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.888 | 1 | 1.48749 / 70.1 | element 1 |
| 2 | 40.538 | 6 | air |  |
| 3 | -33.408 | 1 | 1.48749 / 70.1 | element 2 |
| 4 | 35.505 | 0.5 | air |  |
| 5 | 44.434 | 2.577 | 1.58267 / 46.43 | element 3 |
| 6 | 183.286 | d6 | air |  |
| 7 | 127.766 | 4.6 | 1.62041 / 60.29 | element 4 |
| 8 | -27.179 | 1 | 1.80518 / 25.41 | element 5 |
| 9 | -51.099 | 0.101 | air |  |
| 10 | 49.983 | 2.859 | 1.6779 / 55.38 | element 6 |
| 11 | -76.962 | d11 | air |  |
| 12 | -39.175 | 1 | 1.48749 / 70.1 | element 7 |
| 13 | 46.117 | d13 | air |  |
| 14 | infinity | 7.85 | 1.5168 / 64.04 | element 8 |
| 15 | infinity | 0.5 | air |  |
| 16 | 27.203 | 1.7 | 1.72124 / 38.04 | element 9 |
| 17 | -64.008 | 4.7 | air |  |
| 18 | -17.657 | 1 | 1.74 / 28.28 | element 10 |
| 19 | 32.968 | 1.8 | air |  |
| 20 | 445.167 | 2.342 | 1.6935 / 53.39 | element 11 |
| 21 | -15.553 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 53.022 | mm | 0.212 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 26.511 | mm | 0.106 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space d13 stays the same at both ends; in between the lens G7 moves so that the picture stays
  sharp. The patent gives no middle position.
- Surfaces 14 and 15 are a prism, given as a glass block.
- For close-up pictures at the wide-angle end the lens G7 moves 3 mm towards the image. The
  magnification is then 0.1.
- The table was read by an AI from the text of the patent and traced before it was taken.
