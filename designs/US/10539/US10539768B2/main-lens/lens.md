# Zoom lens for small cameras with an APS-C sensor, 13 elements, 18.5 to 54.04 mm, f/3.54 to 5.87

- lens: US10539768B2/main-lens
- source: US10539768B2
- example: Main lens system, table 7 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 54.04
- f_number: 3.54 to 5.87
- half_field_deg: 36.44 to 14.19
- wavelength_um: 0.5876
- reading: AI

## Description

A standard zoom lens by Canon. It is the main lens in front of the six rear converters of this
patent.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d10 | d12 | d18 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.54 | 36.44 | 29.35 | 3.87 | 2.29 | 3.42 | 8.75 | 35.57 |
| 2 | 34.53 | 4.5 | 21.58 | 9.51 | 4.73 | 1.43 | 7.23 | 4.94 | 49.45 |
| 3 | 54.04 | 5.87 | 14.19 | 2 | 4.96 | 1.2 | 10.77 | 1.41 | 65.39 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.201 | 4 | 1.51633 / 64.1 |  |
| 2 | infinity | 0.2 | air |  |
| 3 | 87.093 | 1.6 | 1.62041 / 60.3 |  |
| 4 | 17.794 | 6.69 | air |  |
| 5 | -275.114 | 1.2 | 1.69680 / 55.5 |  |
| 6 | 17.652 | 0.85 | air |  |
| 7 | 18.819 | 3.98 | 1.84666 / 23.9 |  |
| 8 | 40.701 | d8 | air |  |
| 9 | 514.99 | 1.75 | 1.48749 / 70.2 |  |
| 10 | -39.993 | d10 | air |  |
| 11 | -23.24 | 0.8 | 1.62041 / 60.3 |  |
| 12 | -188.681 | d12 | air |  |
| 13 | 38.777 | 3.25 | 1.69680 / 55.5 |  |
| 14 | -29.086 | 0.2 | air |  |
| 15 | 35.964 | 4.28 | 1.48749 / 70.2 |  |
| 16 | -18.478 | 1 | 1.84666 / 23.9 |  |
| 17 | -50.317 | 1 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | -33.107 | 2.4 | 1.84666 / 23.9 |  |
| 20 | -11.931 | 1.2 | 1.80100 / 35.0 |  |
| 21 | 59.634 | d21 | air |  |
| 22 | 180.914 | 1.7 | 1.52996 / 55.8 |  |
| 23 | -255.105 | 0.2 | air | asphere |
| 24 | infinity | 3.54 | 1.48749 / 70.2 |  |
| 25 | -22.981 | d25 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | 2.3632E-05 | 7.1007E-08 | -1.0968E-09 | 6.2709E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | Main lens system, table 7 in text.md |
| f_2 | focal length | position 2 | 34.53 | mm | 0.138 | printed | Main lens system, table 7 in text.md |
| f_3 | focal length | position 3 | 54.04 | mm | 0.216 | printed | Main lens system, table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
