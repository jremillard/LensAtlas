# Zoom lens, 7 elements, 39.25 to 124.95 mm, f/3.5 to 11.3

- lens: US5825557A/table-1
- source: US5825557A
- example: Table 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.25 to 124.95
- f_number: 3.5 to 11.3
- half_field_deg: 28.85 to 9.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co. Ltd. from the patent "Two-group zoom lens". It has 7 elements
and 3 aspheric surfaces. The focal length is 39.25 to 124.95 mm at f/3.5 to 11.3, with a half field
of 28.85 to 9.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 39.25 | 3.5 | 28.85 | 15.5 | 9.51 |
| 2 | 62.71 | 5.6 | 19.05 | 9.5 | 28.89 |
| 3 | 124.95 | 11.3 | 9.8 | 4.5 | 80.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.309 | 1.1 | 1.62041 / 60.4 | element 1 |
| 2 | -21.895 | 0.5 | air |  |
| 3 | 44.218 | 2 | 1.49023 / 57.6 | element 2, asphere |
| 4 | -65.081 | 0.85 | air |  |
| 5 | 75.255 | 0.86 | 1.883 / 40.8 | element 3 |
| 6 | 16.068 | 0.19 | air |  |
| 7 | 14.904 | 5 | 1.48749 / 70.2 | element 4 |
| 8 | -11.725 | d8 | air |  |
| 9 | -36.855 | 1.3 | 1.49023 / 57.6 | element 5, asphere |
| 10 | 189.549 | 0.3 | air | asphere |
| 11 | 34.684 | 3.2 | 1.5927 / 35.5 | element 6 |
| 12 | -51.099 | 3.6 | air |  |
| 13 | -10.743 | 1.3 | 1.713 / 53.9 | element 7 |
| 14 | -101.739 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 4.16025 | -1.2216E-04 | -8.9406E-07 | 9.4966E-10 | -1.2275E-10 |
| 9 | -18.87734 | 1.0805E-04 | 2.8167E-06 | -7.3905E-08 | 2.8109E-10 |
| 10 | -6580.924 | 1.751E-04 | -2.2087E-06 | 1.0913E-08 | -2.8647E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.25 | mm | 0.157 | printed | Table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.51 | mm | 0.2355 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 62.71 | mm | 0.251 | printed | Table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 28.89 | mm | 0.37626 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 124.95 | mm | 0.5 | printed | Table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 80.3 | mm | 0.7497 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 9 is negative, -36.855. The text of the patent has lost
  the minus sign, but the curvature in Table 2 is printed with it.
- The table was read by an AI from the text of the patent and traced before it was taken.
