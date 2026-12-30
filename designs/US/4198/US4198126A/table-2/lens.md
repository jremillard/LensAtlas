# Zoom lens, 13 elements, 7.5 to 45 mm, f/1.7

- lens: US4198126A/table-2
- source: US4198126A
- example: TABLE 2 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 7.5 to 45
- f_number: 1.7
- half_field_deg: 25 to 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system capable of
macrophotography". It has 13 elements with spherical surfaces only. The focal length is 7.5 to 45 mm
at f/1.7, with a half field of 25 to 4.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 7.5 | 1.7 | 25 | 0.47 | 20.9 | 2.88 | 16.2567 |
| 2 | 45 | 1.7 | 4.5 | 21.42 | 1.88 | 0.95 | 16.27639 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.24 | 1.1 | 1.7618 / 26.6 | element 1 |
| 2 | 35.17 | 7.3 | 1.6775 / 55.4 | element 2 |
| 3 | -171.29 | 0.1 | air |  |
| 4 | 28.07 | 4.3 | 1.6583 / 58.5 | element 3 |
| 5 | 81.65 | d5 | air |  |
| 6 | 38.42 | 0.8 | 1.6935 / 51.8 | element 4 |
| 7 | 11.43 | 4.23 | air |  |
| 8 | -26.48 | 0.8 | 1.6583 / 58.5 | element 5 |
| 9 | 13.1 | 2.7 | 1.8052 / 25.4 | element 6 |
| 10 | 59.12 | d10 | air |  |
| 11 | -9.51 | 0.8 | 1.6935 / 53.4 | element 7 |
| 12 | -92.19 | d12 | air |  |
| 13 | -50.96 | 1.6 | 1.6775 / 55.4 | element 8 |
| 14 | -15.46 | 0.1 | air |  |
| 15 | 35.6 | 1.45 | 1.6775 / 55.4 | element 9 |
| 16 | -55.42 | 13.2 | air |  |
| 17 | 17.05 | 2.02 | 1.6968 / 55.2 | element 10 |
| 18 | -843 | 2.22 | air |  |
| 19 | -24.75 | 0.94 | 1.7618 / 26.6 | element 11 |
| 20 | 18.32 | 1.54 | air |  |
| 21 | 77.57 | 2.66 | 1.6214 / 61.3 | element 12 |
| 22 | -20.07 | 0.22 | air |  |
| 23 | 17.83 | 2.4 | 1.6214 / 61.3 | element 13 |
| 24 | -123.72 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.5 | mm | 1.1 | printed | TABLE 2 in text.md |
| f_2 | focal length | position 2 | 45 | mm | 1.1 | printed | TABLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths 7.5 to 45 are round numbers. The table gives 7.71 to 43.9, and the image
  stays in place.
- The settings for close-up pictures are not read here.
- The table was read by an AI from the text of the patent and traced before it was taken.
