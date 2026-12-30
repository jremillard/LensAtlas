# Single-lens objective for DVD, NA 0.6, f 2.1 mm, for a near light source

- lens: US5835473A/example-1
- source: US5835473A
- example: Example 1, table 1 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.1
- magnification: -0.1426533524
- numerical_aperture: 0.6
- wavelength_um: 0.65
- reading: AI

## Description

A single lens with two aspheric faces by Asahi Glass. It takes the light of the laser directly,
without a collimator lens. It can also read CDs if the light source is moved.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 650 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.23 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.08559.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4404 | 2.02 | 1.522 | objective, asphere |
| 2 | -2.3869 | 1 | air | asphere |
| 3 | infinity | 0.6 | 1.55 | cover layer of the disc |
| 4 | infinity | 0.0030733 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -0.63544 | -7.890765E-04 | -1.386583E-03 |
| 2 | -13.603118 | 7.598318E-03 | -5.882977E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.0084 | printed | table in text.md |
| magnification | magnification |  | -0.1426533524 | 1 | 0.000571 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is the printed distance from object to image (L), less lens, working distance
  and cover layer.
- For CD (1.2 mm) the text moves the light source closer: the distance from object to image becomes
  14.76 mm.
- Aperture: the numerical aperture at the object is the printed one at the disc, 0.6, times the
  magnification.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.004 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
