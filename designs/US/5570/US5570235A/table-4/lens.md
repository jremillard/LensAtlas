# Zoom lens, 7 elements, 36.25 to 77.12 mm, f/4.3 to 9.2

- lens: US5570235A/table-4
- source: US5570235A
- example: Table 4 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.25 to 77.12
- f_number: 4.3 to 9.2
- half_field_deg: 30.2 to 15.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Compact zoom lens". It has 7
elements and 1 aspheric surface. The focal length is 36.25 to 77.12 mm at f/4.3 to 9.2, with a half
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
| 1 | 36.25 | 4.3 | 30.2 | 8.86 | 10.95 |
| 2 | 50 | 6 | 22.9 | 5.72 | 22.32 |
| 3 | 77.12 | 9.2 | 15.6 | 2.81 | 44.76 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.287 | 2.09 | 1.58144 / 40.7 | element 1 |
| 2 | 39.9 | 1.45 | air |  |
| 3 | -11.614 | 1.21 | 1.84666 / 23.8 | element 2 |
| 4 | -24.913 | 0.53 | air |  |
| 5 | -53.34 | 3.51 | 1.50137 / 56.4 | element 3 |
| 6 | -11.525 | 0.1 | air |  |
| 7 | 66.393 | 3.3 | 1.56732 / 42.8 | element 4 |
| 8 | -8.775 | 1.4 | 1.883 / 40.8 | element 5 |
| 9 | -16.9 | d9 | air |  |
| 10 | -51.616 | 2.42 | 1.58547 / 29.9 | element 6, asphere |
| 11 | -24.75 | 3.82 | air |  |
| 12 | -8.58 | 1.4 | 1.804 / 46.6 | element 7 |
| 13 | -34.5 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 1.0806E-04 | 1.3594E-06 | 1.5123E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.25 | mm | 0.145 | printed | Table 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10.95 | mm | 0.2175 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Table 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 22.32 | mm | 0.3 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 77.12 | mm | 0.308 | printed | Table 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 44.76 | mm | 0.46272 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the first lens of the second group stands directly behind a diaphragm at the
  telephoto position. The place is not printed; surface 10 is the front of that lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
