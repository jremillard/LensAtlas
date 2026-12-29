# Single aspheric condenser lens for the lamp of a projector, NA 0.939, f = 23.92 mm

- lens: US5662400A/table-5
- source: US5662400A
- example: Table 5, in text.md
- type: projector condenser
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.92
- numerical_aperture: 0.939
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
- Entrance pupil diameter 48.28.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.40508 | 22.16 | 1.81264 / 25.5 | asphere |
| 2 | 5946.18213 | 11.67 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.37283 | 3.12395E-07 | -1.6279E-08 | 9.18434E-12 | 2.01289E-15 |
| 2 | 1302.388909 | 9.03283E-06 | 7.04027E-09 | 6.98166E-12 | -2.22122E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.92 | mm | 0.0957 | printed | Table 5 in text.md |
| bf | paraxial image from the last surface of the table |  | 11.67 | mm | 0.0467 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The entrance pupil is the printed diameter D1 = 48.28 mm of the first surface. The rays at its
  edge then reach the arc with the printed numerical aperture.
- The table was read by an AI from the text of the patent and traced before it was taken.
