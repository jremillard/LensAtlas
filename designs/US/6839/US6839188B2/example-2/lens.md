# Micro lens sunk into a glass plate for optical discs, NA 0.9, 400 nm

- lens: US6839188B2/example-2
- source: US6839188B2
- example: Design example 2, Tables 3 and 4, in text.md
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.2
- wavelength_um: 0.4
- reading: AI

## Description

A very small disc lens by Sony for a violet laser, half a millimeter wide. A glass of high index
fills an aspheric hollow in a plate. A second plate behind it cancels the coma that appears when the
light comes in at an angle.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 400 nm. The patent prints no Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter 0.36.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | 1.5308 | lens base plate |
| 2 | 0.18697 | 0.1 | 2.4657 | lens, embedded in the base plate, asphere |
| 3 | infinity | 0.1483 | 1.5308 | aberration correction plate |
| 4 | infinity | 0.001 | air | air layer |
| 5 | infinity | 0.1 | 1.62441 | optical disc substrate |
| 6 | infinity | 0 | air |  |

Materials are index at 400 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.880073 | 2.52872E+01 | -1.75444E+02 | 2.80227E+03 | -2.60717E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.2 | mm | 0.0008 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: 2 x focal length x printed numerical aperture (0.9).
- The light comes through the base plate first. Only then the curved face gives the printed focal
  length.
- All rays meet at the printed distance.
- The air layer is 1 micrometer thick, and the disc lies behind it. The light meets on the back of
  the disc substrate.
- The table was read by an AI from the text of the patent and traced before it was taken.
