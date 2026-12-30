# DVD objective used for CD at 785 nm with a light source 65 mm away, NA 0.5

- lens: US6343058B1/reference-objective-cd
- source: US6343058B1
- example: Reference objective lens in text.md, used for CD
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.3244
- magnification: -0.053
- numerical_aperture: 0.5
- wavelength_um: 0.785
- reading: AI

## Description

A single lens with two aspheric faces by Ricoh, made for DVD at 650 nm. With a source at a distance
of 65 mm it is also sharp behind the thicker cover layer of a CD.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 785 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 65 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.0265.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.11872 | 1.795 | 1.582 | objective, asphere |
| 2 | -15.34382 | 1.7041878848 | air | asphere |
| 3 | infinity | 1.2 | 1.573 | cover layer of the disc |
| 4 | infinity | 0 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.51828 | 2.62089E-04 | -1.15589E-04 | -2.28469E-05 | -9.47513E-06 |
| 2 | 14.682633 | 8.0395E-03 | -2.19719E-03 | 3.62251E-04 | -2.57317E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.053 | 1 | 0.000212 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The wave error printed for this use is 0.02 waves.
- The distance from the lens to the disc is not printed. It was chosen so that the paraxial focus is
  on the back of the cover layer (index of the disc 1.573).
- Aperture: the numerical aperture at the object is the printed one at the disc, 0.5, times the
  magnification.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.022 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
