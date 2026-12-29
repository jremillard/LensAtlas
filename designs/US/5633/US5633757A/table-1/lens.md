# Projection lens for a television tube, 84.99 mm

- lens: US5633757A/table-1
- source: US5633757A
- example: Table I (embodiment 1), in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 84.99
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projection television, by Goldstar (LG). It throws the picture of a one-color tube on a
screen of 60 to 70 inches. The strong second group is a cemented pair of glass, against the color
errors of the green tube; the other lenses are aspheric plastic. A cooling liquid stands between the
last lens and the tube. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1148.44 from surface 1.
- Stop: surface 3.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 81 mm
  for drawings.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.70009 | 6 | 1.4915 / 57.9 | asphere |
| 2 | 100.57599 | 18.79 | air | asphere |
| 3 | infinity | 17 | air | stop |
| 4 | 71.17807 | 23.029 | 1.6031 / 60.7 |  |
| 5 | -90.82699 | 4 | 1.7552 / 27.5 |  |
| 6 | -161.4041 | 14.365 | air |  |
| 7 | -960.38209 | 7.059 | 1.4915 / 57.9 | asphere |
| 8 | -155.87479 | 34 | air | asphere |
| 9 | -46.18203 | 3.3 | 1.50 / 52.0 | asphere |
| 10 | -49.0167 | 8 | 1.435 | cooling liquid |
| 11 | infinity | 13 | 1.563 | front plate of the tube |
| 12 | -350 | 0 | air | phosphor |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.14278 | -1.2928E-07 | -4.2533E-10 | 1.5913E-14 | 2.2409E-17 |
| 2 | 3.03468 | -2.2978E-07 | -5.2783E-10 | 1.2357E-13 | -2.1059E-17 |
| 7 | 0 | 3.2759E-07 | 4.3299E-10 | 4.9903E-13 | -3.318E-16 |
| 8 | 12.78419 | 1.8182E-06 | 2.1562E-10 | 1.1299E-12 | -4.4354E-16 |
| 9 | 0.3167 | -1.7305E-06 | 2.516E-09 | -1.6231E-12 | 5.4321E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.99 | mm | 0.34 | printed | Table VII |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radii of surfaces 5 and 10 are printed as "-90.8269.9" and "-49.0167G"; they are read as
  -90.82699 and -49.0167.
- The focal length comes out 0.3 % longer than printed. The indices are for the d line, the printed
  value is probably for the green light of the tube.
- The patent says only that the F-number is below 1.05 and the half field over 35 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
