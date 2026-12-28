# Zoom lens, 17 elements, 71.4 to 294 mm, f/4.03 to 5.83

- lens: US7158315B2/table-6
- source: US7158315B2
- example: Table 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 294
- f_number: 4.03 to 5.83
- half_field_deg: 17.36 to 4.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 71.4 to 294 mm at f/4.03 to 5.83, with a half field of
17.36 to 4.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 4.03 | 17.365 | 4.92513 | 35.77592 | 24.34764 | 40.005964 |
| 2 | 134.9 | 4.61 | 8.98 | 37.53918 | 21.59232 | 24.24866 | 51.495525 |
| 3 | 294 | 5.83 | 4.145 | 59.35524 | 1 | 24.69346 | 75.009313 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.343 | 1.8 | 1.721507 / 29.23 | element 1 |
| 2 | 69.3904 | 7.9665 | 1.496999 / 81.54 | element 2 |
| 3 | -294.8326 | 0.2 | air |  |
| 4 | 122.8189 | 2.685 | 1.651597 / 58.55 | element 3 |
| 5 | 181.6203 | d5 | air |  |
| 6 | -3611.5709 | 1.4 | 1.756998 / 47.82 | element 4 |
| 7 | 49.7266 | 0.4871 | air |  |
| 8 | 57.7644 | 5.3831 | 1.84666 / 23.78 | element 5 |
| 9 | -42.0999 | 1.4 | 1.620041 / 36.26 | element 6 |
| 10 | 53.1079 | 4.0773 | air |  |
| 11 | -38.0886 | 1.4 | 1.800999 / 34.97 | element 7 |
| 12 | -502.7476 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 97.5978 | 3.6622 | 1.651597 / 58.55 | element 8 |
| 15 | -81.83 | 0.2 | air |  |
| 16 | 48.0953 | 4.9666 | 1.496999 / 81.54 | element 9 |
| 17 | -62.0949 | 1.4 | 1.800999 / 34.97 | element 10 |
| 18 | 268.7785 | 0.2 | air |  |
| 19 | 38.8902 | 3.2836 | 1.696797 / 55.53 | element 11 |
| 20 | 54.2852 | d20 | air |  |
| 21 | 78.0173 | 2 | 1.84666 / 23.78 | element 12 |
| 22 | 24.6186 | 3.7355 | 1.51633 / 64.14 | element 13 |
| 23 | -185.346 | 3 | air |  |
| 24 | 176.2975 | 4.6442 | 1.740769 / 27.79 | element 14 |
| 25 | -25.6263 | 0.2072 | air |  |
| 26 | -25.4689 | 1.4 | 1.806098 / 40.92 | element 15 |
| 27 | 35.9916 | 3.3747 | air |  |
| 28 | 32.3977 | 4.1609 | 1.698947 / 30.13 | element 16 |
| 29 | -160.3892 | 4.5174 | air |  |
| 30 | -28.3572 | 1.4 | 1.58913 / 61.13 | element 17 |
| 31 | -96.5409 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 134.9 | mm | 0.54 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
