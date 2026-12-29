# Projection lens for a television tube, 85 mm

- lens: US5633757A/table-5
- source: US5633757A
- example: Table V (embodiment 5), in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 85.0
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

- Object at a distance of 1165.19 from surface 1.
- Stop: surface 3.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 81 mm
  for drawings.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.5517 | 6.3 | 1.4915 / 57.9 | asphere |
| 2 | 105.27984 | 20.172 | air | asphere |
| 3 | infinity | 12 | air | stop |
| 4 | 71 | 25.888 | 1.6030 / 60.7 |  |
| 5 | -95 | 3.6 | 1.81965 / 22.5 |  |
| 6 | -154.15415 | 11.132 | air |  |
| 7 | -389.26313 | 7.422 | 1.4915 / 57.9 | asphere |
| 8 | -129.66159 | 34.146 | air | asphere |
| 9 | -45 | 3.3 | 1.5000 / 52.0 | asphere |
| 10 | -48 | 8.5 | 1.435 | cooling liquid |
| 11 | infinity | 13 | 1.563 | front plate of the tube |
| 12 | -350 | -0.35 | air | phosphor |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.35068 | -1.8379E-07 | -4.7515E-10 | 6.4348E-14 | 1.5099E-17 |
| 2 | 3.28379 | -4.1059E-07 | -3.9179E-10 | 6.7282E-14 | 4.637E-18 |
| 7 | -9.75709 | 6.4591E-07 | 1.7801E-11 | 1.1137E-12 | -5.4687E-16 |
| 8 | 10.06411 | 1.9537E-06 | 6.5521E-10 | 8.4533E-13 | -2.259E-16 |
| 9 | 0.31927 | -1.9883E-06 | 2.417E-09 | -1.6435E-12 | 6.3355E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | Table VII |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the last surface is negative: the best focus of the design lies a little in front
  of the inner face of the tube.
- Surface 3: the patent prints the thickness 0.000. But it also prints D12 = 32.20 between the first
  and the second group, which is 20.172 + 12.03. With 12.0 mm the focal length is right (85.2
  instead of 83.8 mm) and the focus is three times sharper, so 0.000 is a misprint.
- The focal length comes out 0.2 % longer than printed. The indices are for the d line, the printed
  value is probably for the green light of the tube.
- The patent says only that the F-number is below 1.05 and the half field over 35 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
