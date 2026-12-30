# Wide projection lens with light entering at the stop, 28 mm, F/2.5

- lens: US6188524B1/example-2
- source: US6188524B1
- example: Example 2, table 3 in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 28.0
- f_number: 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projector with reflecting liquid crystal panels, by Minolta. A small mirror at the stop
lets the light for the panels in from the side. A prism behind the lens joins the three colors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 845 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 20.9.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.1109 | 3 | 1.49140/57.82 |  |
| 2 | 25.9317 | 22.66 | air | asphere |
| 3 | -104.936 | 3 | 1.76241/49.45 |  |
| 4 | 55.2563 | 13.62 | air |  |
| 5 | 27917.5984 | 9.99 | 1.68878/26.76 |  |
| 6 | -99.7675 | 27.26 | air |  |
| 7 | 157.4126 | 10.9 | 1.49576/69.23 |  |
| 8 | -104.6019 | 33.1 | air |  |
| 9 | 95.0227 | 7.03 | 1.48847/70.28 |  |
| 10 | -957.8819 | 1.11 | air |  |
| 11 | infinity | 40.38 | air | stop |
| 12 | 420.0516 | 4.94 | 1.83350/21.00 |  |
| 13 | 56.5979 | 4.01 | air |  |
| 14 | 138.5886 | 8.49 | 1.73521/52.24 |  |
| 15 | -103.2509 | 14.31 | air |  |
| 16 | 53.0391 | 18.59 | 1.48750/70.44 |  |
| 17 | -169.8101 | 5.93 | air |  |
| 18 | infinity | 42 | 1.51680/64.20 |  |
| 19 | infinity | 10 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.92441 | 3.59196E-06 | -3.01941E-09 | 2.66352E-12 | 3.13873E-15 | -4.65878E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28 | mm | 0.112 | printed | table |
| bf | paraxial image from the last surface |  | 10 | mm | 0.08 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- ε of the patent is K + 1.
- Field: the greatest height of the picture on the panel is 20.9 mm (Ymax).
- The table was read by an AI from the text of the patent and traced before it was taken.
