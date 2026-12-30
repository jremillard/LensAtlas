# Wide-angle zoom lens for a compact camera, 9 elements, 28.805 to 80.6363 mm, f/3.6 to 7

- lens: US5867325A/embodiment-3
- source: US5867325A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.805 to 80.6363
- f_number: 3.6 to 7
- half_field_deg: 37.48 to 14.865
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon for a compact camera on 35 mm film, with a field of about 75 degrees at the
short end. Groups of negative, positive and negative power. 9 elements, all surfaces spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 28.805 | 3.6 | 37.48 | 19.238 | 9.5159 | 15.8915 |
| 2 | 44.3046 | 4.72 | 25.88 | 10.5111 | 6.3618 | 30.0264 |
| 3 | 80.6363 | 7 | 14.865 | 1.92 | 4.101 | 58.558 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.6153 | 1.408 | 1.79668 / 45.37 | element 1 |
| 2 | 16.5253 | 5.288 | air |  |
| 3 | 20.832 | 3.84 | 1.80458 / 25.50 | element 2 |
| 4 | 32.821 | d4 | air |  |
| 5 | 36.8162 | 3.456 | 1.56883 / 56.05 | element 3 |
| 6 | -67.7923 | 2.56 | air |  |
| 7 | 12.8474 | 3.072 | 1.62280 / 57.03 | element 4 |
| 8 | 44.9067 | 0.896 | air |  |
| 9 | -106.2553 | 1.024 | 1.80458 / 25.50 | element 5 |
| 10 | 14.5488 | 0.896 | air |  |
| 11 | 26.1364 | 3.968 | 1.58144 / 40.76 | element 6 |
| 12 | -12.1979 | 1.28 | 1.79668 / 45.37 | element 7 |
| 13 | -21.2128 | 0.64 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -43.2743 | 2.56 | 1.64831 / 33.75 | element 8 |
| 16 | -17.4168 | 3.956 | air |  |
| 17 | -12.0751 | 1.536 | 1.77279 / 49.45 | element 9 |
| 18 | -54.0782 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.805 | mm | 0.1152 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 44.3046 | mm | 0.1772 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 80.6363 | mm | 0.3225 | printed | Table 3 in text.md |
| bf_1 | back focal distance | position 1 | 15.8915 | mm | 0.03 | printed | Table 3 in text.md |
| bf_2 | back focal distance | position 2 | 30.0264 | mm | 0.045 | printed | Table 3 in text.md |
| bf_3 | back focal distance | position 3 | 58.558 | mm | 0.088 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 5.253 for the space behind surface 2, in tables 3 and 7. With it the first group
  has a focal length of -39.156 instead of the printed -39.1922. The space was calculated from this
  number: 5.288. All focal lengths and image distances of the lens then agree to four digits.
- Table 3 prints .79668 for the index of element 1. Table 7 has 1.79668.
- Table 7 of the patent prints the same lens again (embodiment 7 there), focused by moving a part of
  its second group.
- The table was read by an AI from the text of the patent and traced before it was taken.
