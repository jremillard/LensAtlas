# Blue-laser disc objective of three lenses, NA 0.85, f 2 mm

- lens: US6590717B2/embodiment-1
- source: US6590717B2
- example: Embodiment 1 in text.md
- type: optical disc objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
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
- Entrance pupil diameter 3.4.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.06 | 1.62 | 1.53017 | first lens |
| 2 | -3.06 | 0.4 | 1.72949 | second lens, cemented |
| 3 | -29 | 1 | air |  |
| 4 | 1.402969 | 1.931 | 1.77855 | third lens, asphere |
| 5 | infinity | 0.15 | air |  |
| 6 | infinity | 0.1 | 1.61736 | cover layer of the disc |
| 7 | infinity | 0.0002351 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -1.043332 | 3.917135E-02 | 8.884507E-03 | -3.43969E-03 | 6.070736E-03 | -3.002026E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.008 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text calls the index of the cover layer "n32"; the later embodiments call it nd.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.003 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
