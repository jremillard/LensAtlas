# Single aspheric condenser lens for the lamp of a projector, NA 0.917, f = 50.29 mm

- lens: US5662400A/table-7
- source: US5662400A
- example: Table 7, in text.md
- type: projector condenser
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.29
- numerical_aperture: 0.917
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
- Entrance pupil diameter 92.08.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.70426 | 67.25 | 1.47439 / 66.6 | asphere |
| 2 | -29.22089 | 18 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.466251 | 5.71806E-07 | -4.96779E-10 | 1.7469E-13 | -2.26709E-17 |
| 2 | -24.108959 | 5.62262E-06 | -3.68196E-09 | 1.41795E-12 | -2.26534E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.29 | mm | 0.201 | printed | Table 7 in text.md |
| bf | paraxial image from the last surface of the table |  | 18 | mm | 0.072 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The entrance pupil is the printed diameter D1 = 92.3 mm of the first surface, made 0.22 mm
  smaller, because the printed surface ends there. The rays at its edge then reach the arc with the
  printed numerical aperture.
- The table was read by an AI from the text of the patent and traced before it was taken.
