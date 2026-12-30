# Zoom lens, 6 elements, 1 to 1.667 mm, f/3.5 to 4.5

- lens: US4195912A/table-i
- source: US4195912A
- example: TABLE I in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.667
- f_number: 3.5 to 4.5
- half_field_deg: 26 to 16
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements
with spherical surfaces only. The focal length is 1 to 1.667 mm at f/3.5 to 4.5, with a half field
of 26 to 16 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 |
|---|---|---|---|---|---|
| 1 | 1 | 3.5 | 26 | 0.8367 | 1.0103 |
| 2 | 1.667 | 4.5 | 16 | 0.0225 | 1.3233 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.23815 | 0.036 | 1.744 / 44.9 | element 1 |
| 2 | 0.52874 | 0.1711 | air |  |
| 3 | 0.53579 | 0.099 | 1.80518 / 25.5 | element 2 |
| 4 | 0.62689 | d4 | air |  |
| 5 | 0.59616 | 0.0675 | 1.6968 / 55.6 | element 3 |
| 6 | 3.76112 | 0.0045 | air |  |
| 7 | 0.4317 | 0.063 | 1.6779 / 55.5 | element 4 |
| 8 | 1.6554 | 0.0779 | air |  |
| 9 | -28.69185 | 0.027 | 1.80518 / 25.5 | element 5 |
| 10 | 0.33789 | 0.108 | air |  |
| 11 | 2.99972 | 0.1162 | 1.76182 / 26.5 | element 6 |
| 12 | -1.2919 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | TABLE I in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.0103 | mm | 0.003 | printed | TABLE I in text.md |
| f_2 | focal length | position 2 | 1.667 | mm | 0.00667 | printed | TABLE I in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1.3233 | mm | 0.003 | printed | TABLE I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a shortest focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
