# Single aspheric condenser lens for the lamp of a projector, NA 0.916, f = 50.69 mm

- lens: US5662400A/table-9
- source: US5662400A
- example: Table 9, in text.md
- type: projector condenser
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.69
- numerical_aperture: 0.916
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
- Entrance pupil diameter 93.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.60588 | 67.35 | 1.47439 / 66.6 | asphere |
| 2 | -30.01322 | 18 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.506181 | 1.89999E-06 | -5.69252E-10 | -1.97403E-13 | 2.42419E-16 |
| 2 | -110.198876 | 3.86796E-06 | -3.59486E-09 | 1.52995E-12 | -2.46557E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.69 | mm | 0.203 | printed | Table 9 in text.md |
| bf | paraxial image from the last surface of the table |  | 18 | mm | 0.072 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The entrance pupil is the printed diameter D1 = 93 mm of the first surface. The rays at its edge
  then reach the arc with the printed numerical aperture.
- The table was read by an AI from the text of the patent and traced before it was taken.
