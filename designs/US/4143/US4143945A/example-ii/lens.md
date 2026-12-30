# Camera lens, 7 elements, 100 mm, f/2.8

- lens: US4143945A/example-ii
- source: US4143945A
- example: Example II, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Small retro-focus wide angle
photographic lens system". It has 7 elements with spherical surfaces only. The focal length is 100
mm at f/2.8, with a half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.22 | 4.49 | 1.6516 / 58.6 | element 1 |
| 2 | 73.68 | 6.21 | air |  |
| 3 | 95.43 | 11.44 | 1.6779 / 50.7 | element 2 |
| 4 | 2280.7 | 0.35 | air |  |
| 5 | 313.12 | 4.04 | 1.62041 / 60.3 | element 3 |
| 6 | 36.24 | 28.07 | air |  |
| 7 | 85.63 | 21.96 | 1.8044 / 39.6 | element 4 |
| 8 | -226.37 | 14.91 | air |  |
| 9 | -109.82 | 7.68 | 1.80518 / 25.4 | element 5 |
| 10 | 120.09 | 3.96 | air |  |
| 11 | -1087.71 | 11.75 | 1.618 / 63.4 | element 6 |
| 12 | -51.82 | 0.35 | air |  |
| 13 | -421.05 | 8.46 | 1.64 / 60.2 | element 7 |
| 14 | -103.5 | 129.727103 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example II in text.md |
| bf | paraxial focus from the last surface of the table |  | 129.72 | mm | 0.519 | printed | lens table of Example II in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The glass of element 7 is printed as "1.64000.60.2", which is 1.64 / 60.2.
- r14 is printed as 103.50 without its minus sign. With the minus the printed focal length and back
  focus come out.
