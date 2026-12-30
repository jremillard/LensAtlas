# Zoom lens, 8 elements, 36 to 101.96 mm, f/3.8 to 10.8

- lens: US5825557A/table-5
- source: US5825557A
- example: Table 5 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 101.96
- f_number: 3.8 to 10.8
- half_field_deg: 31 to 11.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co. Ltd. from the patent "Two-group zoom lens". It has 8 elements
and 3 aspheric surfaces. The focal length is 36 to 101.96 mm at f/3.8 to 10.8, with a half field of
31 to 11.95 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 36 | 3.8 | 31 | 15.2 | 10.61 |
| 2 | 52.97 | 5.6 | 22.2 | 9.8 | 26.24 |
| 3 | 101.96 | 10.8 | 11.95 | 4.3 | 71.32 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.335 | 1.68 | 1.62041 / 60.3 | element 1 |
| 2 | 38.336 | 1.38 | air |  |
| 3 | 13.375 | 4.16 | 1.48749 / 70.3 | element 2 |
| 4 | -14.742 | 1.18 | 1.80236 / 47.3 | element 3 |
| 5 | 626.493 | 0.49 | air |  |
| 6 | 47.611 | 2.02 | 1.49023 / 57.6 | element 4 |
| 7 | -73.366 | 0.1 | air | asphere |
| 8 | 45.184 | 3.6 | 1.48749 / 70.3 | element 5 |
| 9 | -14.488 | d9 | air |  |
| 10 | -978.783 | 1.4 | 1.49023 / 57.6 | element 6, asphere |
| 11 | 22.706 | 0.2 | air | asphere |
| 12 | 18.825 | 4.268 | 1.5927 / 35.3 | element 7 |
| 13 | -49.343 | 2.6485 | air |  |
| 14 | -11.781 | 1.3 | 1.806 / 39.6 | element 8 |
| 15 | 1570.958 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 47.184 | 1.7662E-04 | 2.2948E-07 | 1.7346E-08 | -2.4432E-10 |
| 10 | -141891 | 1.112E-04 | 1.3896E-06 | -2.5173E-08 | 2.1179E-10 |
| 11 | 3.83576 | 1.9922E-05 | 8.387E-08 | -1.1496E-08 | 5.8056E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Table 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10.61 | mm | 0.216 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 52.97 | mm | 0.212 | printed | Table 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26.24 | mm | 0.31782 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 101.96 | mm | 0.408 | printed | Table 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 71.32 | mm | 0.61176 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 10 is negative, -978.783. The text of the patent has
  lost the minus sign, but the curvature in Table 6 is printed with it.
- The table was read by an AI from the text of the patent and traced before it was taken.
