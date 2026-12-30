# Reproduction lens, 8 elements, 81.4 to 82.04 mm, f/5 to 4.96

- lens: US5247394A/table-3
- source: US5247394A
- example: Table 3 in text.md
- type: reproduction lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 81.4 to 82.04
- f_number: 5 to 4.96
- wavelength_um: 0.5461
- reading: AI

## Description

A reproduction lens by Asahi Kogaku Kogyo K.K. from the patent "Reading zoom lens system". It has 8
elements with spherical surfaces only. The focal length is 81.4 to 82.04 mm at f/5 to 4.96. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | magnification | object distance | F-number | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 82.04 | -0.214 | 414.457827 | 5 | 10.5 | 56.91441 |
| 2 | 81.72 | -0.178 | 490.241321 | 4.98 | 7.586 | 56.86291 |
| 3 | 81.4 | -0.143 | 600.435075 | 4.96 | 4.665 | 56.90014 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.605 | 3.9 | 1.65844 / 50.9 | element 1 |
| 2 | 1559.956 | 1.971 | air |  |
| 3 | 25.615 | 6.495 | 1.7432 / 49.3 | element 2 |
| 4 | 38.73 | 4.985 | 1.74 / 28.3 | element 3 |
| 5 | 19.387 | 23.988 | air |  |
| 6 | -15.208 | 2 | 1.62588 / 35.7 | element 4 |
| 7 | -46.363 | 4.641 | 1.741 / 52.6 | element 5 |
| 8 | -20.06 | 0.1 | air |  |
| 9 | 3029.03 | 3.833 | 1.60311 / 60.7 | element 6 |
| 10 | -54.33 | d10 | air |  |
| 11 | -182.111 | 2 | 1.80518 / 25.4 | element 7 |
| 12 | 88.168 | 2.647 | air |  |
| 13 | 102.568 | 5.967 | 1.72825 / 28.5 | element 8 |
| 14 | -102.568 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.04 | mm | 0.328 | printed | Table 3 in text.md |
| m_1 | magnification | position 1 | -0.214 |  | 0.00107 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 81.72 | mm | 0.327 | printed | Table 3 in text.md |
| m_2 | magnification | position 2 | -0.178 |  | 0.00089 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 81.4 | mm | 0.326 | printed | Table 3 in text.md |
| m_3 | magnification | position 3 | -0.143 |  | 0.000715 | printed | Table 3 in text.md |
| bf | paraxial image from the last surface, with the cover glass of the sensor | position 1 | 56.99 | mm | 0.23 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is Example 2 of the patent. The file called example-2 is its Example 3, because the program
  counted the tables.
- The patent prints the magnifications but no object distance. The object distance and the last
  thickness are calculated from them.
- Table 4 prints d10 in the reverse order, 4.665, 7.586, 10.500. Only with 10.500 at the
  magnification -0.214 do the printed focal lengths follow, and the image stays in one place, near
  the printed back focus of 56.99 in all three positions. Table 6 has the same fault. So the order
  is turned here.
- The table was read by an AI from the text of the patent and traced before it was taken.
