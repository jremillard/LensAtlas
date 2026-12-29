# Single aspheric condenser lens for the lamp of a projector, NA 0.937, f = 23.98 mm

- lens: US5662400A/table-4
- source: US5662400A
- example: Table 4, in text.md
- type: projector condenser
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.98
- numerical_aperture: 0.937
- wavelength_um: 0.5461
- reading: AI

## Description

A single thick lens with two aspheric surfaces, by Mitsubishi Electric. It collects a very wide cone
of light from the arc of a discharge lamp and sends it out as a parallel beam, to light the liquid
crystal panels of a video projector. The table runs against the light: parallel light comes from the
left and is focused on the arc.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 48.22.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.32801 | 23.25 | 1.81264 / 25.5 | asphere |
| 2 | 1111.37614 | 11.04 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.373162 | 8.84265E-07 | -1.61358E-08 | 8.3256E-12 | -1.02808E-15 |
| 2 | 1987.392541 | 9.64944E-06 | 7.33417E-09 | 7.022E-12 | -2.27056E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.98 | mm | 0.0959 | printed | Table 4 in text.md |
| bf | paraxial image from the last surface of the table |  | 11.04 | mm | 0.0442 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The entrance pupil is the printed diameter D1 = 48.22 mm of the first surface. The rays at its
  edge then reach the arc with the printed numerical aperture.
- The table was read by an AI from the text of the patent and traced before it was taken.
