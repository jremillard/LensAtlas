# Zoom lens, 7 elements, 36.28 to 77.12 mm, f/4.3 to 9.2

- lens: US5570235A/table-2
- source: US5570235A
- example: Table 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.28 to 77.12
- f_number: 4.3 to 9.2
- half_field_deg: 30.2 to 15.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact zoom lens". It has 7
elements and 2 aspheric surfaces. The focal length is 36.28 to 77.12 mm at f/4.3 to 9.2, with a half
field of 30.2 to 15.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 36.28 | 4.3 | 30.2 | 8.65 | 10.96 |
| 2 | 50 | 6 | 23 | 5.58 | 22.26 |
| 3 | 77.12 | 9.2 | 15.6 | 2.72 | 44.61 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.48 | 2.12 | 1.58144 / 40.7 | element 1 |
| 2 | 44.845 | 1.36 | air |  |
| 3 | -12.413 | 1.44 | 1.84666 / 23.8 | element 2 |
| 4 | -30.825 | 0.88 | air |  |
| 5 | -78.309 | 3.43 | 1.50137 / 56.4 | element 3 |
| 6 | -11.94 | 0.1 | air |  |
| 7 | 54.519 | 3.12 | 1.56732 / 42.8 | element 4 |
| 8 | -8.963 | 1.4 | 1.83481 / 42.7 | element 5 |
| 9 | -18.936 | d9 | air |  |
| 10 | -55.042 | 2.32 | 1.58547 / 29.9 | element 6, asphere |
| 11 | -27.514 | 3.89 | air | asphere |
| 12 | -8.575 | 1.4 | 1.804 / 46.6 | element 7 |
| 13 | -32.517 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 1.3809E-04 | 1.6803E-06 | 1.3881E-09 |
| 11 | 0 | 2.0111E-05 | 7.2824E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.28 | mm | 0.145 | printed | Table 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10.96 | mm | 0.21768 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Table 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 22.26 | mm | 0.3 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 77.12 | mm | 0.308 | printed | Table 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 44.61 | mm | 0.46272 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the first lens of the second group stands directly behind a diaphragm at the
  telephoto position. The place is not printed; surface 10 is the front of that lens.
- The radius of surface 9 is printed as 18.936. Used here: -18.936. Then all three focal lengths and
  image distances fit within 0.3 %; the other three examples have the minus sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
