# Single aspheric condenser lens for the lamp of a projector, NA 0.908, f = 27.25 mm

- lens: US5662400A/table-12
- source: US5662400A
- example: Table 12, in text.md
- type: projector condenser
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.25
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
- Entrance pupil diameter 50.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.15895 | 35.51 | 1.47439 / 66.6 | asphere |
| 2 | -16.04335 | 11 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.591232 | 3.04813E-05 | -5.0788E-08 | 6.45958E-12 | 1.23781E-13 |
| 2 | -874.054943 | 2.05548E-05 | -6.56635E-08 | 8.60952E-11 | -4.16011E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.25 | mm | 0.109 | printed | Table 12 in text.md |
| bf | paraxial image from the last surface of the table |  | 11 | mm | 0.044 | printed | Table 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The entrance pupil is the printed diameter D1 = 50 mm of the first surface. The rays at its edge
  then reach the arc with the printed numerical aperture.
- The table was read by an AI from the text of the patent and traced before it was taken.
