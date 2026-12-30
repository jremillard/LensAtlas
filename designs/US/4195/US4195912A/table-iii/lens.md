# Zoom lens, 7 elements, 1 to 1.6618 mm, f/3.5 to 4.5

- lens: US4195912A/table-iii
- source: US4195912A
- example: TABLE III in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.6618
- f_number: 3.5 to 4.5
- half_field_deg: 26.5 to 17
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system". It has 7 elements
with spherical surfaces only. The focal length is 1 to 1.6618 mm at f/3.5 to 4.5, with a half field
of 26.5 to 17 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 |
|---|---|---|---|---|---|
| 1 | 1 | 3.5 | 26.5 | 0.9693 | 1.0921 |
| 2 | 1.6618 | 4.5 | 17 | 0.0234 | 1.4318 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.15763 | 0.0374 | 1.68893 / 31.1 | element 1 |
| 2 | 0.60114 | 0.1591 | air |  |
| 3 | 44.8368 | 0.0281 | 1.62041 / 60.3 | element 2 |
| 4 | 1.1906 | 0.0047 | air |  |
| 5 | 0.78579 | 0.1404 | 1.69895 / 30.1 | element 3 |
| 6 | 9.49502 | d6 | air |  |
| 7 | 0.65685 | 0.0702 | 1.6935 / 53.4 | element 4 |
| 8 | 21.5609 | 0.0047 | air |  |
| 9 | 0.52625 | 0.0655 | 1.6779 / 55.5 | element 5 |
| 10 | 0.96597 | 0.1296 | air |  |
| 11 | -4.79524 | 0.04679 | 1.80518 / 25.5 | element 6 |
| 12 | 0.41378 | 0.1123 | air |  |
| 13 | 1.48136 | 0.131 | 1.61293 / 37 | element 7 |
| 14 | -0.99788 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | TABLE III in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.0921 | mm | 0.003 | printed | TABLE III in text.md |
| f_2 | focal length | position 2 | 1.6618 | mm | 0.00665 | printed | TABLE III in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1.4318 | mm | 0.003 | printed | TABLE III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints only the short value of the space behind surface 6. The claims print both: 0.9693
  and 0.0234.
- All lengths are for a shortest focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
