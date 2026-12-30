# Zoom viewfinder with real image, 0.29 to 0.7 times, 4 lenses

- lens: US5970266A/embodiment-2
- source: US5970266A
- example: Second embodiment in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 33.47
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom viewfinder for a compact camera by Olympus. A biconcave lens stands still, two
positive lenses behind it move for zooming. They form a picture between two prisms, and one eyepiece
lens shows it to the eye. This is the second embodiment. 5 surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13, the pupil of the eye.
- Aperture: 5 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d6 |
|---|---|---|---|---|
| 1 | 33.47 | 8.8 | 3.72 | 0.59 |
| 2 | 19.58 | 3.66 | 4.46 | 5 |
| 3 | 13.54 | 1.25 | 1.69 | 10.16 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.319 | 1 | 1.58423 / 30.49 | element 1, asphere |
| 2 | 8.54 | d2 | air |  |
| 3 | 7.603 | 1.68 | 1.49241 / 57.66 | element 2, asphere |
| 4 | -16.767 | d4 | air |  |
| 5 | -8.484 | 3.21 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -4.758 | d6 | air | asphere |
| 7 | infinity | 14.35 | 1.52542 / 55.78 | prism, unfolded |
| 8 | infinity | 1.2 | air |  |
| 9 | 9.102 | 29.5 | 1.52542 / 55.78 | prism, unfolded, front face is the field lens |
| 10 | infinity | 1.55 | air |  |
| 11 | 12.554 | 2.1 | 1.49241 / 57.66 | element 4, asphere |
| 12 | -61.222 | 16.5 | air |  |
| 13 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.23606E-03 | -9.14606E-05 | 4.37143E-06 | -8.2012E-08 |
| 3 | 0 | -6.23293E-04 | -3.99039E-06 | 6.61955E-06 | -5.02208E-07 |
| 5 | 0 | -3.25812E-03 | -7.10093E-06 | -8.58985E-06 | 1.38858E-07 |
| 6 | 0 | -4.56725E-04 | 1.9219E-05 | 5.98359E-07 | -7.09479E-08 |
| 11 | 0 | -1.1936E-04 | 1.9029E-06 | -6.8942E-08 | 6.7482E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.29 |  | 0.01 | printed | Second embodiment in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.49 |  | 0.01 | printed | Second embodiment in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.7 |  | 0.01 | printed | Second embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.289, 0.480, 0.696 in the positions 1 to 3;
  the light reaches the eye with -0.64 to -0.37 diopters. The picture is upside down in the
  calculation; the mirrors or prisms of the real finder turn it upright.
- The table was read by an AI from the text of the patent and traced before it was taken.
