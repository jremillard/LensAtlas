# Lens for a small camera with two plastic lenses, 4.09873 mm, F/2.8

- lens: US6097551A/table-1
- source: US6097551A
- example: Table 1, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere, conic
- materials: glass names
- configurations: 1
- object: finite
- focal_length_mm: 4.09873
- f_number: 2.8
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

- Object at a distance of 503.622 from surface 1.
- Stop: surface 4.
- Aperture: 1.6001 mm diameter at the stop.
- Field: object heights up to 310.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.9397 | 5.08731 | STYRENE |  |
| 2 | 1.5323 | 2.89159 | air | asphere |
| 3 | infinity | 0.92114 | air |  |
| 4 | infinity | 0.18423 | air | stop |
| 5 | 6.0166 | 2.21905 | ACRYLIC | asphere |
| 6 | -2.0489 | 4.67874 | air | asphere |

Index at 546.1 nm: STYRENE 1.59495, ACRYLIC 1.49354.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.13889 | 1.3599E-03 | 2.1563E-03 | -6.1775E-03 | 2.4938E-03 | 2.6865E-05 | -1.4075E-04 |
| 5 | -47.668 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | -0.72577 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.09873 | mm | 0.01 | printed | Table 1 |
| magnification | magnification |  | -0.008 |  | 0.0002 | printed | Table 1 |
| bf | paraxial image from the last surface of the table |  | 4.67874 | mm | 0.02 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index. ACRYLIC, STYRENE and POLYCARB have the index
  that the same company prints in other patents, the glasses that of the makers' data.
- The table was read by an AI from the text of the patent and traced before it was taken.
