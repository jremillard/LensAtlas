# Objective for DVD at 650 nm, NA 0.6, f 3.3 mm

- lens: US6343058B1/reference-objective-dvd
- source: US6343058B1
- example: Reference objective lens in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- numerical_aperture: 0.6
- wavelength_um: 0.65
- reading: AI

## Description

A single lens with two aspheric faces by Ricoh, made for DVD at 650 nm. The patent combines it with
several coupling lenses, so that it also reads and writes CDs.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 650 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.9628.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.11872 | 1.795 | 1.586 | objective, asphere |
| 2 | -15.34382 | 1.8888423468 | air | asphere |
| 3 | infinity | 0.6 | 1.58 | cover layer of the disc |
| 4 | infinity | 0 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.51828 | 2.62089E-04 | -1.15589E-04 | -2.28469E-05 | -9.47513E-06 |
| 2 | 14.682633 | 8.0395E-03 | -2.19719E-03 | 3.62251E-04 | -2.57317E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.0132 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives the index of the discs as 1.580 at 650 nm.
- The distance from the lens to the disc is not printed. It was chosen so that the paraxial focus is
  on the back of the cover layer (index of the disc 1.58).
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.005 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
