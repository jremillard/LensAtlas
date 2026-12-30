# Light, compact lens for a digital camera, 33.4 mm, f/0.88

- lens: US7075736B1/table-1
- source: US7075736B1
- example: Table 1, FIG. 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.37436
- f_number: 0.878
- wavelength_um: 0.5876
- reading: AI

## Description

A short, light and very fast camera lens by Boeing for small aircraft and spacecraft. Its front lens
is 38 mm wide and the whole lens only 49 mm long.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter 38.
- Field: image heights up to 4.242641.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.81299 | 12.96409 | 1.55232/63.46 | PSK3, asphere |
| 2 | -66.62921 | 0.4783454 | air |  |
| 3 | -58.04508 | 0.7271603 | 1.71736/29.51 | SF1 |
| 4 | 750.8621 | 1.210387 | air |  |
| 5 | infinity | 8.921799 | air | stop |
| 6 | 40.10207 | 0.9818026 | 1.71736/29.51 | SF1, asphere |
| 7 | 12.00049 | 13.44143 | 1.744/44.72 | LAF2 |
| 8 | -91.26881 | 6.413307 | air |  |
| 9 | -12.6565 | 3.257546 | 1.744/44.72 | LAF2 |
| 10 | -32.03257 | 1.012579 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.4562032 |
| 6 | -2.897021 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.37436 | mm | 0.133 | printed | Table 1, FIG. 1, in text.md |
| bf | paraxial image behind the last surface |  | 1.012579 | mm | 0.05 | printed | Table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the lens an aperture of 38 mm, which is f/0.88. The light of the full aperture is
  not sharp in the trace: the blur shrinks as the lens is stopped down, which fits the plots at
  f/0.9 and f/2.4.
- The table was read by an AI from the text of the patent and traced before it was taken.
