# Zoom lens, 11 elements, 1 to 1.589 mm

- lens: US4170402A/embodiment-1
- source: US4170402A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.589
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Very compact wide-angle zoom lens system".
It has 11 elements with spherical surfaces only. The focal length is 1 to 1.589 mm. The table gives
2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d19 |
|---|---|---|---|---|
| 1 | 1 | 1.258 | 0.0288 | 1.537961 |
| 2 | 1.589 | 0.2649 | 0.0912 | 2.012106 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.254 | 0.0815 | 1.72342 / 38 | element 1 |
| 2 | 1.1981 | 0.3014 | air |  |
| 3 | -64.0574 | 0.1935 | 1.80518 / 25.4 | element 2 |
| 4 | -1.7706 | 0.0611 | 1.51118 / 51 | element 3 |
| 5 | 2.17 | d5 | air |  |
| 6 | 4.3124 | 0.0815 | 1.72 / 42.1 | element 4 |
| 7 | 1.2007 | 0.4016 | 1.6485 / 45.8 | element 5 |
| 8 | -1.4631 | 0.0766 | air |  |
| 9 | 1.1928 | 0.0652 | 1.72342 / 38 | element 6 |
| 10 | 0.6313 | d10 | air |  |
| 11 | 0.6403 | 0.0978 | 1.804 / 46.6 | element 7 |
| 12 | 3.7617 | 0.057 | air |  |
| 13 | -0.8881 | 0.0468 | 1.744 / 44.7 | element 8 |
| 14 | 0.5475 | 0.4244 | 1.67003 / 47.3 | element 9 |
| 15 | -0.8106 | 0.0815 | air |  |
| 16 | 3.7634 | 0.0615 | 1.78472 / 25.7 | element 10 |
| 17 | 0.842 | 0.0619 | air |  |
| 18 | 3.9741 | 0.0823 | 1.58921 / 41.1 | element 11 |
| 19 | -1.5948 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 1.589 | mm | 0.00636 | printed | Embodiment 1 in text.md |
| f_I | focal length of surfaces 1 to 5 |  | -1.7813 | mm | 0.00713 | printed | f_1 below the table, text.md |
| f_II | focal length of surfaces 6 to 10, first position |  | 11.8158 | mm | 0.0473 | printed | f_2 below the table, text.md |
| f_III | focal length of the last lens group |  | 1.3883 | mm | 0.00555 | printed | f_3 below the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives a field angle of 84 degrees at the short end, a half field of 42 degrees.
- Misprints corrected: radii 13, 15 and 19 are printed without a minus sign. They are negative in
  the other embodiments, and only so do both focal lengths follow (within 0.1 %; as printed, 29 %
  off).
- The table was read by an AI from the text of the patent and traced before it was taken.
