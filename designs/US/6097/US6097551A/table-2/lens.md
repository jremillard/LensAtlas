# Lens for a small camera with two plastic lenses, 4.16672 mm, F/2.82

- lens: US6097551A/table-2
- source: US6097551A
- example: Table 2, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere, conic
- materials: glass names
- configurations: 1
- object: finite
- focal_length_mm: 4.16672
- f_number: 2.82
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

- Object at a distance of 512.386 from surface 1.
- Stop: surface 4.
- Aperture: 1.5956 mm diameter at the stop.
- Field: object heights up to 308.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.8906 | 4.9 | STYRENE |  |
| 2 | 1.584 | 2.88 | air | asphere |
| 3 | infinity | 0.95 | air |  |
| 4 | infinity | 0.19 | air | stop |
| 5 | 6.2277 | 2.4 | ACRYLIC | asphere |
| 6 | -2.0793 | 3.37 | air | asphere |
| 7 | infinity | 0.55 | C5 |  |
| 8 | infinity | 1.00005 | air |  |

Index at 546.1 nm: STYRENE 1.59495, ACRYLIC 1.49354, C5 1.52458.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.13889 | -4.3543E-03 | 9.265E-03 | -9.9861E-03 | 4.0803E-03 | -6.4199E-04 | 3.4693E-06 |
| 5 | -49.915 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | -0.74312 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.16672 | mm | 0.01 | printed | Table 2 |
| magnification | magnification |  | -0.008 |  | 0.0002 | printed | Table 2 |
| bf | paraxial image from the last surface of the table |  | 1.00005 | mm | 0.02 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index. ACRYLIC, STYRENE and POLYCARB have the index
  that the same company prints in other patents, the glasses that of the makers' data.
- The table was read by an AI from the text of the patent and traced before it was taken.
