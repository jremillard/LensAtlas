# Zoom lens with attachment, 26 elements, 38.354 to 402.72 mm

- lens: US4318592A/example-2-with-table-13-attachment
- source: US4318592A
- example: TABLE 13 in TABLE 9 in text.md
- type: zoom lens with attachment
- elements: 26
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 38.354 to 402.72
- wavelength_um: 0.5876
- reading: AI

## Description

A television zoom lens by Canon with an attachment that is put into an air space in the middle of
the rear group. It makes the focal length 2 times longer and leaves the image in its place.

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

| position | focal length | d13 | d18 | d21 | d44 |
|---|---|---|---|---|---|
| 1 | 38.354 | 1.53121 | 108.35377 | 5.1081 | 79.53832 |
| 2 | 402.72 | 103.9129 | 6.1374 | 4.9428 | 79.53813 |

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
| 26 | -206.12 | 1.12 | air |  |
| 27 | 44.832 | 3.45 | 1.48749 / 70.1 | element 16 |
| 28 | 55.486 | 0.5 | air |  |
| 29 | 40.135 | 2.2 | 1.80518 / 25.4 | element 17 |
| 30 | 28.641 | 14.48 | 1.48749 / 70.1 | element 18 |
| 31 | -119.24 | 4.47 | air |  |
| 32 | 53.243 | 3.33 | 1.64 / 60.1 | element 19 |
| 33 | 71.46 | 11.36 | air |  |
| 34 | -64.966 | 4.68 | 1.80518 / 25.4 | element 20 |
| 35 | -25.29 | 1.2 | 1.7725 / 49.6 | element 21 |
| 36 | 37.632 | 7.76 | air |  |
| 37 | 142.29 | 8.62 | 1.50137 / 56.4 | element 22 |
| 38 | -100.33 | 2 | air |  |
| 39 | 105.57 | 1.7 | 1.834 / 37.2 | element 23 |
| 40 | 39.996 | 10.09 | 1.64 / 60.1 | element 24 |
| 41 | 263.87 | 0.3 | air |  |
| 42 | 61.244 | 2 | 1.7495 / 35.3 | element 25 |
| 43 | 34.731 | 9.51 | 1.50137 / 56.4 | element 26 |
| 44 | 133.78 | d44 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.354 | mm | 0.153 | printed | TABLE 13 in TABLE 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space D21 at the wide end is printed as 5.0081. Used here: 5.1081. With it the three spaces
  add up to 114.993 as at the long end, the focal length is 19.1530 as printed for the predesign,
  and the image stays at 79.519; with 5.0081 the focal length is 19.186 and the image 0.14 mm off.
- Surfaces 27 to 36 are the attachment of table 13. It stands in the space of 54.55 mm behind
  surface 26 of the zoom lens in table 9.
- The expected focal length is that of the thin-lens predesign. The magnification is 2 times.
- The table was read by an AI from the text of the patent and traced before it was taken.
