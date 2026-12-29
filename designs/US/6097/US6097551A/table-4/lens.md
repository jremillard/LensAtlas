# Lens for a small camera with two plastic lenses, 3.81046 mm, F/2.5

- lens: US6097551A/table-4
- source: US6097551A
- example: Table 4, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, conic
- materials: glass names
- configurations: 1
- object: finite
- focal_length_mm: 3.81046
- f_number: 2.5
- magnification: -0.008
- wavelength_um: 0.54607
- reading: AI

## Description

A cheap wide-angle lens for a small electronic camera, such as one for video calls on a computer, by
U.S. Precision Lens, from the patent "Lenses for electronic imaging systems". It has only two
plastic lenses. The first one is thick and spreads the light, the second one collects it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name. The index is that at the e line (546.1 nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 474.118 from surface 1.
- Stop: surface 6.
- Aperture: 1.811 mm diameter at the stop.
- Field: object heights up to 225.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.286 | 2.29 | STYRENE |  |
| 2 | 1.074 | 1.51 | air | asphere |
| 3 | infinity | 0 | air |  |
| 4 | 2.813 | 3.1 | ACRYLIC |  |
| 5 | -1.913 | 0 | air | asphere |
| 6 | infinity | 3 | air | stop |
| 7 | infinity | 0.5 | C5 |  |
| 8 | infinity | 1.11707 | air |  |

Index at 546.1 nm: STYRENE 1.59495, ACRYLIC 1.49354, C5 1.52458.

| surface | K |
|---|---|
| 2 | -0.31855 |
| 5 | -1.4577 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81046 | mm | 0.01 | printed | Table 4 |
| magnification | magnification |  | -0.008 |  | 0.0002 | printed | Table 4 |
| bf | paraxial image from the last surface of the table |  | 1.11707 | mm | 0.04 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index. ACRYLIC, STYRENE and POLYCARB have the index
  that the same company prints in other patents, the glasses that of the makers' data.
- The table was read by an AI from the text of the patent and traced before it was taken.
