# Light, compact lens for a digital camera, 36.0 mm, f/2

- lens: US7075736B1/table-2
- source: US7075736B1
- example: Table 2, FIG. 4, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.01015
- f_number: 2.001
- wavelength_um: 0.5876
- reading: AI

## Description

A short, light and very fast camera lens by Boeing for small aircraft and spacecraft. This one is
slower and leaves 10 mm of space in front of the chip.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter 18.
- Half field: 11.31371 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.44311 | 7 | 1.55232/63.46 | PSK3, asphere |
| 2 | -160.3136 | 3 | air |  |
| 3 | -26.32848 | 2 | 1.71736/29.51 | SF1 |
| 4 | 16.28292 | 2.128283 | air |  |
| 5 | infinity | 0.7595053 | air | stop |
| 6 | 20.77184 | 2 | 1.71736/29.51 | SF1, asphere |
| 7 | 19.19067 | 4 | 1.744/44.72 | LAF2 |
| 8 | -21.81758 | 10.12526 | air |  |
| 9 | -12.2472 | 2 | 1.744/44.72 | LAF2 |
| 10 | -25.19672 | 10 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.2309592 |
| 6 | -1.327658 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.01015 | mm | 0.144 | printed | Table 2, FIG. 4, in text.md |
| bf | paraxial image behind the last surface |  | 10 | mm | 0.12 | printed | Table 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table names 0.455 µm as the main wavelength, but the printed focal length is that at the d
  line.
- The table was read by an AI from the text of the patent and traced before it was taken.
