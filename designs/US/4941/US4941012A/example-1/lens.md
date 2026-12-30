# Zoom objective of a camera finder, 5 elements, at focal length 12.5 mm

- lens: US4941012A/example-1
- source: US4941012A
- example: Numerical data examples I and II, objective (surfaces 1 to 11)
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 26.425
- wavelength_um: 0.5876
- reading: AI

## Description

The objective of a finder for a compact camera. It zooms from 12.5 to 32 mm by moving two groups,
but the table holds only the shortest setting. Its picture lies on the front face of a prism that
turns it upright. By Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Aperture: 5.502 mm diameter at the stop.
- Half field: 26.425 degrees. The text prints the full angle, 52.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -193.9146 | 1.5593 | 1.49216 / 57.50 |  |
| 2 | 19.5937 | 13.499 | air |  |
| 3 | infinity | 10.854 | air |  |
| 4 | 26.9942 | 2.0006 | 1.72916 / 54.68 |  |
| 5 | -70.3255 | 1.2097 | air |  |
| 6 | -13.2007 | 1.3403 | 1.80518 / 25.43 |  |
| 7 | -56.3597 | 1.0002 | air |  |
| 8 | 60.6809 | 3.0002 | 1.49216 / 57.50 |  |
| 9 | -11.1119 | 6.156 | air | asphere |
| 10 | 188.4302 | 2.4997 | 1.49216 / 57.50 |  |
| 11 | -27.1673 | 16.88 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 9.9485E-05 | -2.7888E-07 | 9.1165E-09 | 0 |
| 11 | 0 | 3.0403E-05 | 8.3713E-07 | -4.7674E-08 | 7.8973E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.549 | mm | 0.0502 | printed | f_1 |
| bf | distance from the last surface to the first picture |  | 16.88 | mm | 0.0675 | printed | d_11, text (31) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Example I prints G of surface 11 (A8) as 0.47674e-7 and example II as -0.47674e-7. The text says
  that the objective is the same. The minus sign is taken, because the edge of the picture is
  sharper with it.
- Left out: the prism and the lens with fine steps (Fresnel) that bring part of the light to a light
  meter, in two versions (surfaces 12 to 18). In example I its center is off the axis in a way that
  the text does not fully describe. In example II the second picture lies 9.6 mm behind the last
  surface by our calculation, and the table has 3.0 mm. All values are in [text.md](../text.md).
- The table was read by an AI from the text of the patent and traced before it was taken.
