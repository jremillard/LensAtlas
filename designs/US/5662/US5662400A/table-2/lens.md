# Single aspheric condenser lens for the lamp of a projector, NA 0.924, f = 26.11 mm

- lens: US5662400A/table-2
- source: US5662400A
- example: Table 2, in text.md
- type: projector condenser
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.11
- numerical_aperture: 0.924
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
- Entrance pupil diameter 49.27.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.08544 | 24.2 | 1.76168 / 27.5 | asphere |
| 2 | -949.05921 | 12.51 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.340219 | 1.78894E-07 | -1.97295E-08 | 3.17991E-11 | -2.88943E-14 |
| 2 | 1228.441377 | 9.14153E-06 | 1.09802E-08 | 1.75878E-11 | -3.5044E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.11 | mm | 0.104 | printed | Table 2 in text.md |
| bf | paraxial image from the last surface of the table |  | 12.51 | mm | 0.05 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The entrance pupil is the printed diameter D1 = 49.27 mm of the first surface. The rays at its
  edge then reach the arc with the printed numerical aperture.
- The table was read by an AI from the text of the patent and traced before it was taken.
