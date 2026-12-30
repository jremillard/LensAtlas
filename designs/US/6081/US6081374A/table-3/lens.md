# Lens of an electronic camera with a finder branch, 4.22 mm, f/2.5, table 3

- lens: US6081374A/table-3
- source: US6081374A
- example: Embodiment 2, Table 3 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.22
- f_number: 2.5
- half_field_deg: 29.4
- wavelength_um: 0.5876
- reading: AI

## Description

The camera path of a system by Asahi (Pentax). Behind the objective a block of glass splits the
light: this path goes on to the sensor and its lenses make the image smaller, the other path goes to
an optical finder. The last plates cover the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.606 | 1.46 | 1.84666 / 23.8 | element 1 |
| 2 | infinity | 0.57 | air |  |
| 3 | -40 | 1.3 | 1.6691 / 55.4 | element 2 |
| 4 | 5 | 13.24 | air | asphere |
| 5 | 6.123 | 1.5 | 1.804 / 46.6 | element 3 |
| 6 | -55.21 | 0.59 | air |  |
| 7 | -9.763 | 0.8 | 1.68893 / 31.1 | element 4 |
| 8 | 5 | 1.54 | air |  |
| 9 | 11.19 | 1.8 | 1.72916 / 54.7 | element 5 |
| 10 | -8.146 | 0.8 | air |  |
| 11 | infinity | 5.6 | 1.51633 / 64.1 | element 6 |
| 12 | infinity | 0.79 | air |  |
| 13 | 11.05 | 2 | 1.7725 / 49.6 | element 7 |
| 14 | -11.05 | 0.18 | air |  |
| 15 | -7.9 | 0.8 | 1.84666 / 23.8 | element 8 |
| 16 | -128.179 | 0.4 | air |  |
| 17 | infinity | 1.2 | 1.51633 / 64.1 | element 9 |
| 18 | infinity | 1.37 | 1.49782 / 66.8 | element 10 |
| 19 | infinity | 0.1 | air |  |
| 20 | infinity | 0.75 | 1.51633 / 64.1 | element 11 |
| 21 | infinity | 1.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -9E-04 | -1.34E-06 | -1.99E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.0169 | printed | Embodiment 2, Table 3 in text.md |
| bf | paraxial focus from the last surface |  | 1.19 | mm | 0.03 | printed | Embodiment 2, Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The block of glass behind the objective is the beam splitter; the last plates are the filters and
  the cover of the sensor.
- Table 3 prints 0.13400E-5 and 0.19900E-5 for A6 and A8 of surface 4. Table 4 prints both with a
  minus sign, for the same lens. Used: the minus signs. With them a pencil at 29.4 degrees is sharp
  to 0.008 mm, with the plus signs to 0.11 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
