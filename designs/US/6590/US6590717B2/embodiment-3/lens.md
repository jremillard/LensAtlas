# Blue-laser disc objective of two plastic lenses, NA 0.85, f 2 mm

- lens: US6590717B2/embodiment-3
- source: US6590717B2
- example: Embodiment 3 in text.md
- type: optical disc objective
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

An objective by Matsushita for discs with a cover layer of 0.1 mm. Two plastic lenses, each with an
aspheric front; the second is flat towards the disc. It is designed so that small assembly errors
give a coma that can be cancelled by tilting the lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 405 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.4.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.14 | 1.3 | 1.5599 | first lens, resin, asphere |
| 2 | 13.8 | 1.2 | air |  |
| 3 | 1.0490944 | 1.2484 | 1.5599 | second lens, resin, asphere |
| 4 | infinity | 0.15 | air |  |
| 5 | infinity | 0.1 | 1.61736 | cover layer of the disc |
| 6 | infinity | 1.7e-06 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.565729 | 1.506741E-03 | 1.851765E-04 | -2.137199E-04 | 8.255417E-05 | -1.889478E-05 |
| 3 | -0.8425991 | 7.116095E-02 | 4.013898E-02 | -2.772649E-02 | 7.731887E-02 | -3.48066E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.008 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.004 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
