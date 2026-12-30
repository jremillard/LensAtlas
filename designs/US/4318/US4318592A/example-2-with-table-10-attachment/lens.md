# Zoom lens with attachment, 25 elements, 28.503 to 299.28 mm

- lens: US4318592A/example-2-with-table-10-attachment
- source: US4318592A
- example: TABLE 10 in TABLE 9 in text.md
- type: zoom lens with attachment
- elements: 25
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.503 to 299.28
- wavelength_um: 0.5876
- reading: AI

## Description

A television zoom lens by Canon with an attachment that is put into an air space in the middle of
the rear group. It makes the focal length 1.5 times longer and leaves the image in its place.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 22. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d13 | d18 | d21 | d42 |
|---|---|---|---|---|---|
| 1 | 28.503 | 1.53121 | 108.35377 | 5.1081 | 79.53266 |
| 2 | 299.28 | 103.9129 | 6.1374 | 4.9428 | 79.53255 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 245.25 | 5.1 | 1.6968 / 55.5 | element 1 |
| 2 | 105.57 | 28.72 | air |  |
| 3 | -190.07 | 4.2 | 1.6968 / 55.5 | element 2 |
| 4 | 2210.7 | 0.2 | air |  |
| 5 | 203.74 | 10.12 | 1.69895 / 30.1 | element 3 |
| 6 | 557.176 | 10.25337 | air |  |
| 7 | -5852.3 | 14.63 | 1.62041 / 60.3 | element 4 |
| 8 | -166.67 | 0.3 | air |  |
| 9 | 256.47 | 4.5 | 1.84666 / 23.9 | element 5 |
| 10 | 107.35 | 26.34 | 1.62041 / 60.3 | element 6 |
| 11 | -489.9 | 0.3 | air |  |
| 12 | 104.18 | 16.51 | 1.62041 / 60.3 | element 7 |
| 13 | 362.86 | d13 | air |  |
| 14 | 200.01 | 2 | 1.804 / 46.6 | element 8 |
| 15 | 41.996 | 11.57 | air |  |
| 16 | -47.853 | 2 | 1.804 / 46.6 | element 9 |
| 17 | 63.411 | 4.95 | 1.92286 / 21.3 | element 10 |
| 18 | -309.498 | d18 | air |  |
| 19 | -59.508 | 1.7 | 1.757 / 47.9 | element 11 |
| 20 | 65.395 | 7.51 | 1.74077 / 27.8 | element 12 |
| 21 | -265.93 | d21 | air |  |
| 22 | -2210.7 | 8.02 | 1.51633 / 64.1 | element 13 |
| 23 | -53.607 | 0.5 | air |  |
| 24 | 99.262 | 10.78 | 1.48749 / 70.1 | element 14 |
| 25 | -46.232 | 1.4 | 1.8061 / 40.9 | element 15 |
| 26 | -206.12 | 1 | air |  |
| 27 | 67.95 | 5.9 | 1.51633 / 64.1 | element 16 |
| 28 | 135.01 | 0.5 | air |  |
| 29 | 46.325 | 1.8 | 1.7552 / 27.5 | element 17 |
| 30 | 33.773 | 11.68 | 1.48749 / 70.1 | element 18 |
| 31 | -119.24 | 8.71 | air |  |
| 32 | -166.67 | 5.02 | 1.72825 / 28.5 | element 19 |
| 33 | -42.65 | 1.5 | 1.7725 / 49.6 | element 20 |
| 34 | 47.696 | 18.44 | air |  |
| 35 | 142.29 | 8.62 | 1.50137 / 56.4 | element 21 |
| 36 | -100.33 | 2 | air |  |
| 37 | 105.57 | 1.7 | 1.834 / 37.2 | element 22 |
| 38 | 39.996 | 10.09 | 1.64 / 60.1 | element 23 |
| 39 | 263.87 | 0.3 | air |  |
| 40 | 61.244 | 2 | 1.7495 / 35.3 | element 24 |
| 41 | 34.731 | 9.51 | 1.50137 / 56.4 | element 25 |
| 42 | 133.78 | d42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.503 | mm | 0.114 | printed | TABLE 10 in TABLE 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space D21 at the wide end is printed as 5.0081. Used here: 5.1081. With it the three spaces
  add up to 114.993 as at the long end, the focal length is 19.1530 as printed for the predesign,
  and the image stays at 79.519; with 5.0081 the focal length is 19.186 and the image 0.14 mm off.
- Surfaces 27 to 34 are the attachment of table 10. It stands in the space of 54.55 mm behind
  surface 26 of the zoom lens in table 9.
- The expected focal length is that of the thin-lens predesign. The magnification is 1.5 times.
- The table was read by an AI from the text of the patent and traced before it was taken.
