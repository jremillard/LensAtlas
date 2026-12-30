# Zoom lens for a photographic enlarger, 10 elements, 95 to 123 mm, f/8 to f/9.4

- lens: US5696633A/table-1
- source: US5696633A
- example: Table 1 in text.md
- type: reproduction lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 95.374 to 122.87
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Nikon for making photographic prints. It stands between paper and film, whose
distance of 556.54 mm does not change. By moving the lens and its front group, the size changes from
1.3 to 3 times. The focal length is 95.374 to 122.87 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 9. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 34.5.
- Image plane at the printed distance, the last thickness.

| position | magnification | object distance | d4 | d19 |
|---|---|---|---|---|
| 1 | -0.76923 | 339.91002 | 0.57917 | 137.79281 |
| 2 | -0.5 | 378.28035 | 5.20468 | 94.79699 |
| 3 | -0.33333 | 400.27264 | 14.38414 | 63.62523 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -178.3555 | 2.31 | 1.845033 / 43.35 | element 1 |
| 2 | 38.7485 | 2.17 | air |  |
| 3 | 40.6244 | 3.01 | 1.677648 / 32.17 | element 2 |
| 4 | -1411.471 | d4 | air |  |
| 5 | 55.5926 | 2.66 | 1.595274 / 67.87 | element 3 |
| 6 | -243.2109 | 0.14 | air |  |
| 7 | 28.8336 | 5.46 | 1.605201 / 65.42 | element 4 |
| 8 | -50.0528 | 7.98 | 1.776511 / 49.45 | element 5 |
| 9 | 31.8972 | 9.8 | air |  |
| 10 | 107.52 | 2.59 | 1.754548 / 35.19 | element 6 |
| 11 | 30.4352 | 4.9 | 1.52037 / 69.98 | element 7 |
| 12 | -47.086 | 1.05 | air |  |
| 13 | 24.8572 | 4.2 | 1.518723 / 64.1 | element 8 |
| 14 | 27.5167 | 19.25 | air |  |
| 15 | -20.7264 | 2.1 | 1.518723 / 64.1 | element 9 |
| 16 | -113.6105 | 2.24 | air |  |
| 17 | 2758.6812 | 6.3 | 1.616859 / 36.98 | element 10 |
| 18 | -29.8412 | 2.1 | 1.605201 / 65.42 | element 11 |
| 19 | -244.6821 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -0.76923 |  | 0.0005 | printed | Table 1 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.0005 | printed | Table 1 in text.md |
| magnification_3 | magnification | position 3 | -0.33333 |  | 0.0005 | printed | Table 1 in text.md |
| bf_1 | distance of the image from the last surface | position 1 | 137.79281 | mm | 0.02 | printed | Table 1 in text.md |
| bf_2 | distance of the image from the last surface | position 2 | 94.79699 | mm | 0.02 | printed | Table 1 in text.md |
| bf_3 | distance of the image from the last surface | position 3 | 63.62523 | mm | 0.02 | printed | Table 1 in text.md |
| f_group_2 | focal length of surfaces 5 to 19 |  | 49.496 | mm | 0.01 | printed | Table 1 in text.md |
| f_front_part | focal length of surfaces 5 to 14 |  | 47.024 | mm | 0.01 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the paper to the film, so the magnification is below 1.
- The radius of surface 19 is printed as -224.6821. Used here: -244.6821, one digit. With it the
  focal lengths 95.37 and 122.87 mm, the group focal lengths 49.496 and -59.948 mm, and all three
  image distances and magnifications follow to 5 digits. As printed the picture would be 4 mm off.
- Printed: f/8.0 to f/9.4, picture diameter 69 mm on the film.
- The diaphragm stands between surfaces 9 and 10. No distance is printed.
- Table 2 and 3 of the patent have other misprints that could not be found: the focal length of the
  front part and the distance from paper to film do not come out. They are left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
