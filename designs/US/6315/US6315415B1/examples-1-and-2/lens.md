# Wide-angle projection lens for reflective liquid crystal panels, screen at 845 mm

- lens: US6315415B1/examples-1-and-2
- source: US6315415B1
- example: examples 1 and 2, projection optical system OP1, table 1, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 28.09
- wavelength_um: 0.5876
- reading: AI

## Description

The projection lens of a projector with reflective liquid crystal panels, by Minolta. The light that
lights the panels enters through the space in front of the stop. The front group has almost no
power. The long glass block behind the lens is the prism that splits and joins the colors. The table
runs from the screen to the panels.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 845 from surface 1.
- Stop: surface 9.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 20.9.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.78096 | 5.5 | 1.49140 / 59.93 |  |
| 2 | 30 | 15.526601 | air | asphere |
| 3 | -174.79218 | 5.5 | 1.654852 / 55.72 |  |
| 4 | 47.92606 | 30.035094 | air |  |
| 5 | -692.00608 | 10 | 1.817727 / 32.22 |  |
| 6 | -96.46593 | 27.308628 | air |  |
| 7 | 198.52936 | 10 | 1.669311 / 54.99 |  |
| 8 | -219.20044 | 38.228567 | air |  |
| 9 | infinity | 0.1 | air | aperture stop |
| 10 | 61.02136 | 10 | 1.487490 / 70.44 |  |
| 11 | -329.08394 | 8.80559 | air |  |
| 12 | -1943.42005 | 10 | 1.798500 / 22.60 |  |
| 13 | 47.99384 | 2.128741 | air |  |
| 14 | 156.53712 | 8.133669 | 1.754500 / 51.57 |  |
| 15 | -90.96977 | 37.694214 | air |  |
| 16 | 57.65593 | 13.443351 | 1.590333 / 59.69 |  |
| 17 | -254.27776 | 0.1 | air |  |
| 18 | infinity | 36 | 1.516800 / 64.12 | color prism |
| 19 | infinity | 5.999753 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.97 | 2.37021E-06 | -4.34844E-09 | 7.08935E-12 | -6.47949E-15 | 1.52778E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.09 | mm | 0.06 | printed | Table 1 in text.md |
| bf | paraxial image from the last surface of the table |  | 5.999753 | mm | 0.05 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the refractive power 1/f = 0.0356 per mm instead of the focal length. The
  expected focal length is calculated from it.
- A10 of surface 2 is printed as 0.647949e-14. With -0.647949e-14 the pictures of points up to the
  corner of the panel are sharp within 0.05 mm at a stop diameter of 8.4 mm, with the printed value
  they are blurred by up to 1.2 mm. So the minus sign is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
