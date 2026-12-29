# Projection lens for a television tube, 91.7 mm, F/1.03

- lens: US4989961A/example-4
- source: US4989961A
- example: example 4, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 91.7
- f_number: 1.03
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for projection television, by Pioneer. It throws the picture of a bright one-color tube on a
screen. Three glass kinds, with a cemented pair in the strong group, correct the color errors, and
aspheric plastic lenses do the rest. The last lens closes the cooling liquid in front of the tube.
The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1012.1 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.26 | 13.57 | 1.589 / 61.3 |  |
| 2 | 127.47 | 3.38 | air |  |
| 3 | 101.44 | 5 | 1.490 / 58.2 | asphere |
| 4 | 122.79 | 7.65 | air |  |
| 5 | 828 | 5 | 1.717 / 29.5 |  |
| 6 | 135.7 | 14.52 | air |  |
| 7 | 75.4 | 25.67 | 1.697 / 55.5 |  |
| 8 | -92.39 | 4 | 1.717 / 29.5 |  |
| 9 | -211.69 | 25.52 | air |  |
| 10 | -3302.63 | 6 | 1.490 / 58.0 | asphere |
| 11 | -228.92 | 28 | air | asphere |
| 12 | -36.93 | 4 | 1.489 / 58.2 | asphere |
| 13 | -55 | 4.7 | 1.437 / 63.8 | cooling liquid |
| 14 | infinity | 10.3 | 1.540 / 55.0 | front plate of the tube |
| 15 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -5.089E-07 | -1.273E-10 | -2.537E-14 | 7.044E-18 |
| 10 | 0 | -2.598E-06 | -8.189E-10 | -1.981E-12 | 1.53E-15 |
| 11 | 0 | -1.504E-06 | -9.033E-10 | -1.314E-12 | 1.252E-15 |
| 12 | -1 | 7.593E-07 | -1.745E-09 | 7.887E-13 | -1.996E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 91.7 | mm | 0.37 | printed | example 4 |
| magnification | magnification, image on the tube | object at the distance above | -0.105 |  | 0.001 | printed | example 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: its distance is not printed. It is calculated from the printed magnification.
- The table of the aspheres is printed the wrong way round: each line, named A_4, A_6, A_8 or A_10,
  holds the four coefficients of one surface, in the order of surfaces 3, 10, 11, 12. In this order
  the light on the axis comes together, in the printed one the lens cannot work.
- Surface 3: the description prints +0.2537E-13 for A8, the claim with the same table prints
  -0.2537E-13. Only the minus sign brings the light on the axis together.
- The outermost 5 to 10 % of the full aperture is not well focused on the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
