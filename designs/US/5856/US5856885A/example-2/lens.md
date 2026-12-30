# Zoom lens, 18 elements, 1.0008 to 13.412 mm, f/2.05 to 2.06

- lens: US5856885A/example-2
- source: US5856885A
- example: TABLE II in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.0008 to 13.412
- f_number: 2.05 to 2.06
- half_field_deg: 31.3 to 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 18 elements with
spherical surfaces only. The focal length is 1.0008 to 13.412 mm at f/2.05 to 2.06, with a half
field of 31.3 to 2.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 17. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d21 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.0008 | 2.05 | 31.3 | 0.291 | 7.798 | 0.471 | 1.068 | 1.990158 |
| 2 | 3.6526 | 2.23 | 8.9 | 5.162 | 2.967 | 0.933 | 0.605 | 1.983978 |
| 3 | 13.412 | 2.06 | 2.5 | 7.545 | 0.543 | 0.498 | 1.04 | 1.99494 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.401 | 0.349 | 1.84666 / 23.8 | element 1 |
| 2 | 8.582 | 1.479 | 1.72916 / 54.7 | element 2 |
| 3 | -259.537 | 0.019 | air |  |
| 4 | 7.989 | 0.888 | 1.755 / 52.3 | element 3 |
| 5 | 17.976 | d5 | air |  |
| 6 | 10.628 | 0.146 | 1.834 / 37.2 | element 4 |
| 7 | 1.719 | 0.836 | air |  |
| 8 | -7.305 | 0.146 | 1.834 / 37.2 | element 5 |
| 9 | 5.059 | 0.019 | air |  |
| 10 | 3.109 | 0.81 | 1.84666 / 23.8 | element 6 |
| 11 | -5.114 | 0.061 | air |  |
| 12 | -4.061 | 0.146 | 1.83481 / 42.7 | element 7 |
| 13 | 463.007 | d13 | air |  |
| 14 | -2.866 | 0.116 | 1.816 / 46.6 | element 8 |
| 15 | 3.838 | 0.371 | 1.84666 / 23.8 | element 9 |
| 16 | infinity | d16 | air |  |
| 17 | 20.309 | 0.464 | 1.78472 / 25.7 | element 10 |
| 18 | -5.006 | 0.019 | air |  |
| 19 | 6.421 | 0.759 | 1.5168 / 64.2 | element 11 |
| 20 | -3.839 | 0.155 | 1.80518 / 25.4 | element 12 |
| 21 | 8.347 | d21 | air |  |
| 22 | 6.131 | 0.851 | 1.48749 / 70.2 | element 13 |
| 23 | -5.064 | 0.019 | air |  |
| 24 | 4.315 | 0.99 | 1.74077 / 27.8 | element 14 |
| 25 | -4.124 | 0.165 | 1.83481 / 42.7 | element 15 |
| 26 | 2.76 | 0.16 | air |  |
| 27 | 4.827 | 1.159 | 1.51823 / 59 | element 16 |
| 28 | -2.03 | 0.165 | 1.80518 / 25.4 | element 17 |
| 29 | -7.551 | 0.271 | air |  |
| 30 | 8.92 | 0.892 | 1.48749 / 70.2 | element 18 |
| 31 | -3.405 | 0 | air |  |
| 32 | infinity | 4.076 | 1.70154 / 41.1 | beam splitter block |
| 33 | infinity | 1.31 | 1.51633 / 64.1 | beam splitter block |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f2_fw | focal length of lens group 2 (surfaces 6 to 13) divided by that of the whole lens in position 1 |  | -2.12 |  | 0.017 | printed | TABLE II in text.md |
| f3_fw | focal length of lens group 3 (surfaces 14 to 16) divided by that of the whole lens in position 1 |  | -3.61 |  | 0.0289 | printed | TABLE II in text.md |
| f5_fw | focal length of lens group 5 (surfaces 22 to 31) divided by that of the whole lens in position 1 |  | 4.12 |  | 0.033 | printed | TABLE II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it between the third and the fourth lens group but does not print the
  distance. The first surface of the fourth group is used.
- The patent prints no focal lengths. They are calculated here; the lens is scaled to a shortest
  focal length of 1 mm.
- D_7 is printed as 0.536 in table II and as 0.836 in the claim with the same lens. Used here:
  0.836.
- The thicknesses of surfaces 17 to 20 are printed as 0.471, 0.464, 0.019, 0.759. Used here: 0.464,
  0.019, 0.759 and 0.155 (one place earlier; the last one is estimated from the other examples). As
  printed, the ratios of the focal lengths below miss by 6 to 14 percent; with the change all four
  fit within 0.2 percent.
- The radius of surface 28 stands in the wrong column of table II, without a sign. The claim prints
  -2.030.
- The table was read by an AI from the text of the patent and traced before it was taken.
