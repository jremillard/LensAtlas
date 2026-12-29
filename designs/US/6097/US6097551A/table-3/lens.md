# Lens for a small camera with two plastic lenses, 4.2508 mm, F/1.84

- lens: US6097551A/table-3
- source: US6097551A
- example: Table 3, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, conic
- materials: glass names
- configurations: 1
- object: finite
- focal_length_mm: 4.2508
- f_number: 1.84
- magnification: -0.009
- wavelength_um: 0.54607
- reading: AI

## Description

A cheap wide-angle lens for a small electronic camera, such as one for video calls on a computer, by
U.S. Precision Lens, from the patent "Lenses for electronic imaging systems". It has only two
plastic lenses. The first one is thick and spreads the light, the second one collects it. A
diffractive surface corrects the colors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name. The index is that at the e line (546.1 nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 463.377 from surface 1.
- Stop: surface 4.
- Aperture: 4.4613 mm diameter at the stop.
- Field: object heights up to 275.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.5616 | 4.34575 | ACRYLIC |  |
| 2 | 2.4466 | 7.85084 | air | asphere |
| 3 | infinity | 2.9 | air |  |
| 4 | 6.4812 | 3.08783 | ACRYLIC | asphere |
| 5 | -5.1558 | 0.001 | air | asphere |
| 6 | -1000 | 0.001 | 10001 | diffractive layer |
| 7 | -998.8 | 7.57866 | air |  |

Index at 546.1 nm: ACRYLIC 1.49354. 10001 is the layer that stands for the diffractive surface.

| surface | K |
|---|---|
| 2 | -0.3994 |
| 4 | -2.431 |
| 5 | -2.2088 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2508 | mm | 0.01 | printed | Table 3 |
| magnification | magnification |  | -0.009 |  | 0.0002 | printed | Table 3 |
| bf | paraxial image from the last surface of the table |  | 7.57866 | mm | 0.02 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index. ACRYLIC, STYRENE and POLYCARB have the index
  that the same company prints in other patents, the glasses that of the makers' data.
- Surfaces 6 and 7 are a thin diffractive lens. The patent writes it as a layer between two very
  weak spheres and has stars in the place of the index. With the index 10001, the usual number of
  the design program for that, the focal length comes out as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
