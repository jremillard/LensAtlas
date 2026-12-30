# Single-lens objective for DVD, NA 0.6, f 3.39 mm

- lens: US5835473A/example-5
- source: US5835473A
- example: Example 5, table 4 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.39
- numerical_aperture: 0.6
- wavelength_um: 0.65
- reading: AI

## Description

A single lens with two aspheric faces by Asahi Glass. It works with parallel light. It can also read
CDs if the light source is moved.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 650 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 4.068.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.10926 | 2.6 | 1.522 | objective, asphere |
| 2 | -6.30064 | 1.57 | air | asphere |
| 3 | infinity | 0.6 | 1.55 | cover layer of the disc |
| 4 | infinity | -0.0023781 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -0.511527 | 4.899411E-04 | -9.780337E-05 |
| 2 | -45.548177 | 3.571194E-03 | -1.638704E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.39 | mm | 0.0136 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- For CD (1.2 mm) the light source is near: the distance from object to image is 70.17 mm.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.004 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
