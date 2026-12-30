# Zoom viewfinder, 0.4 to 0.69 times

- lens: US5471271A/embodiment-4-ordinary
- source: US5471271A
- example: Embodiment 4-ordinary in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- half_field_deg: 25.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode variable
magnification finder optical system". It has 6 elements and 5 aspheric surfaces and shows the scene
0.4 to 0.69 times as large as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3000 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Half field: 25.85 degrees at the weakest magnification.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d4 | d6 | d8 |
|---|---|---|---|---|
| 1 | 25.85 | 4.6855 | 7.3994 | 1 |
| 2 | 19.3 | 1.8736 | 5.2024 | 6.01 |
| 3 | 14.6 | 1.2065 | 1 | 10.8795 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.2049 | 1.5 | 1.58423 / 30.49 | element 1 |
| 2 | 7.4474 | 1 | air | asphere |
| 3 | 12.911 | 3 | 1.49241 / 57.66 | element 2, asphere |
| 4 | -51.6679 | d4 | air |  |
| 5 | 6.3076 | 3.038 | 1.49241 / 57.66 | element 3, asphere |
| 6 | 8.2961 | d6 | air |  |
| 7 | 20.8296 | 2.376 | 1.49241 / 57.66 | element 4 |
| 8 | -15.9006 | d8 | air | asphere |
| 9 | 15.1399 | 21 | 1.49241 / 57.66 | element 5 |
| 10 | infinity | 1 | air |  |
| 11 | infinity | 23.5 | 1.49241 / 57.66 | plate or prism, drawn straight |
| 12 | infinity | 2.82 | air |  |
| 13 | 22.0057 | 3.2 | 1.49241 / 57.66 | element 6 |
| 14 | -18.5419 | 20 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.7964E-03 | -1.7032E-05 | 2.6913E-06 |
| 3 | 0 | -1.0443E-03 | 1.3806E-05 | 8.3061E-07 |
| 5 | 0 | -5.1418E-04 | 3.0992E-08 | -3.7232E-07 |
| 8 | 0 | 1.3005E-04 | -6.2158E-07 | -1.9779E-08 |
| 14 | 0 | 7.4822E-05 | -5.0612E-07 | 5.4551E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.4 |  | 0.006 | printed | Embodiment 4-ordinary in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.53 |  | 0.006 | printed | Embodiment 4-ordinary in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.69 |  | 0.0069 | printed | Embodiment 4-ordinary in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.399, 0.530, 0.690 in the positions 1 to 3;
  the light reaches the eye with -0.41 to -0.30 diopters. The picture is upside down in the
  calculation (minus sign); the prism of the real finder turns it upright. For an object at 3 m it
  is -0.46, -0.46, -0.46 diopters.
- The patent prints P = 1 + K. The table is the one for ordinary photography. The prisms are drawn
  straight.
- The object distance is not printed. With 3 m, as in the lenses of embodiments 1 and 2 here, the
  light leaves about equally converging at every magnification.
- The patent prints the space behind surface 4 as D2. It is D1; the magnifications prove it.
- Surface 8: A8 is printed as -1.9779e-8 here and +1.9779e-8 for the same lens in the panoramic
  table. Both are kept as printed; the difference is too small to see in the rays.
- The table was read by an AI from the text of the patent and traced before it was taken.
