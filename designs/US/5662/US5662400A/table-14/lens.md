# Single aspheric condenser lens for the lamp of a projector, NA 0.908, f = 26.61 mm

- lens: US5662400A/table-14
- source: US5662400A
- example: Table 14, in text.md
- type: projector condenser
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.61
- numerical_aperture: 0.908
- wavelength_um: 0.5461
- reading: AI

## Description

A single thick lens with two aspheric surfaces, by Mitsubishi Electric. It collects a very wide cone
of light from the arc of a discharge lamp and sends it out as a parallel beam, to light the liquid
crystal panels of a video projector. The table runs against the light: parallel light comes from the
left and is focused on the arc. This version is of a glass that can stand the heat of the lamp.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 48.73.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.15456 | 34.37 | 1.47439 / 66.6 | asphere |
| 2 | -14.93995 | 12.7 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.249136 | -1.55675E-06 | 1.06717E-07 | -3.41697E-10 | 3.59955E-13 |
| 2 | -26.787534 | 1.14151E-04 | -3.72153E-07 | 4.92253E-10 | -2.23123E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.61 | mm | 0.106 | printed | Table 14 in text.md |
| bf | paraxial image from the last surface of the table |  | 12.7 | mm | 0.0508 | printed | Table 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The entrance pupil is the printed diameter D1 = 48.8 mm of the first surface, made 0.071 mm
  smaller, because the printed surface ends there. The rays at its edge then reach the arc with the
  printed numerical aperture.
- The table was read by an AI from the text of the patent and traced before it was taken.
