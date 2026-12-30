# Single-lens objective for DVD, NA 0.6, f 3.44 mm, for a near light source

- lens: US5835473A/example-7
- source: US5835473A
- example: Example 7, table 5 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.44
- magnification: -0.1592356688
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

- Object at a distance of 24.15 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.09554.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3614 | 3.2 | 1.522 | objective, asphere |
| 2 | -4.03254 | 1.81 | air | asphere |
| 3 | infinity | 0.9 | 1.55 | cover layer of the disc |
| 4 | infinity | 0.0009341 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -0.611482 | -7.624724E-04 | -1.330437E-04 |
| 2 | -12.747749 | 1.694423E-03 | -2.371494E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.44 | mm | 0.0138 | printed | table in text.md |
| magnification | magnification |  | -0.1592356688 | 1 | 0.000637 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is the printed distance from object to image (L), less lens, working distance
  and cover layer.
- The lens is a compromise for DVD and CD: it is designed for a cover layer of 0.9 mm, which no disc
  has. The table has the numbers for 0.9 mm.
- Aperture: the numerical aperture at the object is the printed one at the disc, 0.6, times the
  magnification.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.001 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
