# Micro lens sunk into a glass plate for optical discs, NA 0.65, 655 nm

- lens: US6839188B2/example-1
- source: US6839188B2
- example: Design example 1, Tables 1 and 2, in text.md
- type: optical disc lens
- elements: 0
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.38
- wavelength_um: 0.655
- reading: AI

## Description

A very small disc lens by Sony for a red laser, half a millimeter wide. A glass of high index fills
an aspheric hollow in a plate. A second plate behind it cancels the coma that appears when the light
comes in at an angle.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 655 nm. The patent prints no Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter 0.494.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | 1.485379 | lens base plate |
| 2 | 0.29356 | 0.12 | 2.2579 | lens, embedded in the base plate, asphere |
| 3 | infinity | 0.4 | 1.682604 | aberration correction plate |
| 4 | infinity | 0.089127 | air | air layer |

Materials are index at 655 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.580094 | 4.82335E+00 | -7.68474E+00 | 3.13719E+01 | -2.38232E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.38 | mm | 0.00152 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: 2 x focal length x printed numerical aperture (0.65).
- The light comes through the base plate first. Only then the curved face gives the printed focal
  length.
- All rays meet at the printed distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
