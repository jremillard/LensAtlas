# Zoom lens, 12 elements, 1 to 9.67 mm, f/1.66 to 2.77

- lens: US6344932B1/example-12
- source: US6344932B1
- example: Example 12 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.67
- f_number: 1.66 to 2.77
- half_field_deg: 27.8 to 3.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 12 elements and 4 aspheric surfaces. The focal length is 1 to 9.67 mm at f/1.66 to
2.77, with a half field of 27.8 to 3.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.66 | 27.8 | 0.14 | 2.55 | 1.35 | 0.61 | 0.7932528 |
| 2 | 5.69 | not given | not given | 1.94 | 0.75 | 0.62 | 1.34 | 0.778544 |
| 3 | 9.67 | 2.77 | 3.1 | 2.28 | 0.41 | 1.42 | 0.54 | 0.7929029 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.549 | 0.19 | 1.84666 / 23.8 | element 1 |
| 2 | 3.399 | 1.01 | 1.696797 / 55.5 | element 2 |
| 3 | -103.267 | 0.05 | air |  |
| 4 | 3.12 | 0.65 | 1.696797 / 55.5 | element 3 |
| 5 | 8.39 | d5 | air |  |
| 6 | 7.257 | 0.14 | 1.882997 / 40.8 | element 4 |
| 7 | 1.026 | 0.45 | air |  |
| 8 | -1.164 | 0.22 | 1.58913 / 61.1 | element 5, asphere |
| 9 | 1.548 | 0.06 | air |  |
| 10 | 1.864 | 0.36 | 1.84666 / 23.8 | element 6 |
| 11 | 33.249 | d11 | air |  |
| 12 | infinity | 0.22 | air | stop |
| 13 | 1.374 | 0.89 | 1.583126 / 59.4 | element 7, asphere |
| 14 | -5.165 | 0.04 | air | asphere |
| 15 | 1.981 | 0.15 | 1.92286 / 18.9 | element 8 |
| 16 | 1.225 | d16 | air |  |
| 17 | 2.137 | 0.5 | 1.496999 / 81.6 | element 9, asphere |
| 18 | -5.015 | d18 | air |  |
| 19 | infinity | 0.44 | 1.5168 / 64.2 | element 10 |
| 20 | infinity | 0.18 | 1.55232 / 63.4 | element 11 |
| 21 | infinity | 0.21 | 1.55671 / 58.6 | element 12 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -3.84075 | -2.266E-01 | -8.47209E-02 | 8.17709E-01 | 1.22051E+00 | -6.42821E+00 |
| 13 | -1.56685 | 2.48801E-02 | 1.58914E-03 | -2.08932E-03 | 1.65441E-03 | 0 |
| 14 | 2.93617 | 1.83007E-02 | 8.75775E-03 | -9.87352E-03 | 4.5953E-03 | 0 |
| 17 | -12.5951 | 1.25462E-01 | -1.04111E-01 | -1.7842E-02 | 1.37751E-01 | -9.32434E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.12 | printed | Example 12 in text.md |
| f_2 | focal length | position 2 | 5.69 | mm | 0.12 | printed | Example 12 in text.md |
| f_3 | focal length | position 3 | 9.67 | mm | 0.12 | printed | Example 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The list of spaces calls the second one D10; it belongs to surface 11, the last of the second
  unit, which the table marks as variable.
- The table was read by an AI from the text of the patent and traced before it was taken.
