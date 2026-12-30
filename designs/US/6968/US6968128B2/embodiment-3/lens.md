# Zoom lens, 7 elements, 4.65 to 8.86 mm, f/2.88 to 4.08

- lens: US6968128B2/embodiment-3
- source: US6968128B2
- example: Numerical Embodiment 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.65 to 8.86
- f_number: 2.88 to 4.08
- half_field_deg: 35.75 to 20.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera having the same". It has
7 elements and 3 aspheric surfaces. The focal length is 4.65 to 8.86 mm at f/2.88 to 4.08, with a
half field of 35.75 to 20.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 4.65 | 2.88 | 35.75 | 7.51 | 2.44 | 1.444529 |
| 2 | 6.75 | not given | not given | 3.91 | 5.17 | 1.443184 |
| 3 | 8.86 | 4.08 | 20.7 | 2.02 | 7.91 | 1.433996 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.96 | 1.2 | 1.74013 / 49.2 | element 1 |
| 2 | 3.125 | 1.61 | air | asphere |
| 3 | 5.787 | 1.7 | 1.84666 / 23.9 | element 2 |
| 4 | 11.186 | d4 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | 4 | 2 | 1.7433 / 49.3 | element 3, asphere |
| 7 | -11.431 | 0.2 | air |  |
| 8 | -27.218 | 0.7 | 1.83243 / 23.9 | element 4 |
| 9 | 4.828 | 2.21 | air | asphere |
| 10 | 44.071 | 1.3 | 1.622296 / 53.2 | element 5 |
| 11 | -17.547 | d11 | air |  |
| 12 | 11.053 | 1.6 | 1.696797 / 55.5 | element 6 |
| 13 | 136.453 | 1.25 | air |  |
| 14 | infinity | 1.6 | 1.51633 / 64.1 | element 7 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.1804 | 2.21207E-03 | 6.47021E-05 | -5.03611E-06 | 2.27215E-07 |
| 6 | 0.315667 | -1.1716E-03 | -9.96037E-05 | -9.51895E-06 | -5.32423E-07 |
| 9 | 0 | 4.07929E-03 | 4.90436E-04 | -9.55969E-05 | 1.901E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.65 | mm | 0.0186 | printed | Numerical Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 6.75 | mm | 0.027 | printed | Numerical Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 8.86 | mm | 0.0354 | printed | Numerical Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of variable spaces calls the second row D9. D9 is constant here; the row belongs to D11,
  and with it the printed focal lengths follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
