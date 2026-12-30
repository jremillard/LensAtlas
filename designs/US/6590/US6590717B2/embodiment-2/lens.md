# Blue-laser disc objective of three lenses, NA 0.85, f 1.8 mm

- lens: US6590717B2/embodiment-2
- source: US6590717B2
- example: Embodiment 2 in text.md
- type: optical disc objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- numerical_aperture: 0.85
- wavelength_um: 0.405
- reading: AI

## Description

An objective by Matsushita for discs with a cover layer of 0.1 mm. A cemented pair with spherical
faces corrects the color error; the last lens has one aspheric face and is flat towards the disc. It
is designed so that small assembly errors give a coma that can be cancelled by tilting the lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 405 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.06.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5 | 2 | 1.49892 | first lens |
| 2 | -2.5 | 0.4 | 1.74188 | second lens, cemented |
| 3 | -40 | 0.68 | air |  |
| 4 | 1.1430334 | 1.5699 | 1.77855 | third lens, asphere |
| 5 | infinity | 0.15 | air |  |
| 6 | infinity | 0.1 | 1.61736 | cover layer of the disc |
| 7 | infinity | 0.00017 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -0.9242255 | 5.904687E-02 | 2.003212E-02 | -8.180677E-03 | 2.240878E-02 | -1.725607E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.0072 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.001 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
