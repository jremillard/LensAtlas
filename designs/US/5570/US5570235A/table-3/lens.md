# Zoom lens, 7 elements, 36.25 to 77.12 mm, f/4.3 to 9.2

- lens: US5570235A/table-3
- source: US5570235A
- example: Table 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.25 to 77.12
- f_number: 4.3 to 9.2
- half_field_deg: 30.3 to 15.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact zoom lens". It has 7
elements and 1 aspheric surface. The focal length is 36.25 to 77.12 mm at f/4.3 to 9.2, with a half
field of 30.3 to 15.6 degrees. The table gives 3 positions.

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
| 1 | 36.25 | 4.3 | 30.3 | 8.7 | 10.79 |
| 2 | 50 | 6 | 23 | 5.7 | 22.05 |
| 3 | 77.12 | 9.2 | 15.6 | 2.92 | 44.27 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.874 | 2.05 | 1.64769 / 33.8 | element 1 |
| 2 | 27.552 | 1.5 | air |  |
| 3 | -12.423 | 1.2 | 1.84666 / 23.8 | element 2 |
| 4 | -29.567 | 1.26 | air |  |
| 5 | -126.465 | 2.31 | 1.48749 / 70.2 | element 3 |
| 6 | -12.481 | 0.1 | air |  |
| 7 | 88.929 | 2.99 | 1.56732 / 42.8 | element 4 |
| 8 | -7.885 | 1.4 | 1.83481 / 42.7 | element 5 |
| 9 | -15.094 | d9 | air |  |
| 10 | -36.528 | 2.22 | 1.58547 / 29.9 | element 6, asphere |
| 11 | -23.035 | 4.08 | air |  |
| 12 | -8.03 | 1.4 | 1.804 / 46.6 | element 7 |
| 13 | -25.766 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 10 | 0 | 1.1987E-04 | 2.0391E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.25 | mm | 0.145 | printed | Table 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10.79 | mm | 0.2175 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Table 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 22.05 | mm | 0.3 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 77.12 | mm | 0.308 | printed | Table 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 44.27 | mm | 0.46272 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the first lens of the second group stands directly behind a diaphragm at the
  telephoto position. The place is not printed; surface 10 is the front of that lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
