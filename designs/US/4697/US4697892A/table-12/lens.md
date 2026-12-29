# Projection lens for a television tube, 73.4 mm, F/1

- lens: US4697892A/table-12
- source: US4697892A
- example: Table XII, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 73.4
- f_number: 1.0
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for projection television, by U.S. Precision Lens. It throws the picture of a bright
one-color tube on a screen. A weak front lens with an asphere corrects the errors of the wide beam.
The strong middle group and the negative lens at the tube are mostly of acrylic. The table runs from
the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -892.38 | 8.29 | 1.491 / 57.2 | asphere |
| 2 | 5973.19 | 33.88 | air |  |
| 3 | 53.56 | 20.31 | 1.491 / 57.2 |  |
| 4 | 2636.84 | 7.86 | air | asphere |
| 5 | 102.02 | 13.71 | 1.491 / 57.2 | asphere |
| 6 | -143.94 | 39.81 | air | asphere |
| 7 | -37.78 | 2 | 1.491 / 57.2 | asphere |
| 8 | infinity | 7.624129 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.01 | -7.26E-07 | 1.09E-10 | -5.08E-14 | 6.31E-18 |
| 4 | 0.01 | 6.26E-07 | 1.23E-10 | 1.09E-13 | -6.13E-17 |
| 5 | 0.01 | -7.27E-08 | -9.93E-12 | -8.04E-15 | -2.41E-18 |
| 6 | 0.01 | 1.17E-07 | 5.75E-10 | -4.76E-13 | 1.96E-16 |
| 7 | 0.01 | -6.42E-06 | 3.26E-09 | -2.02E-12 | 8.39E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 73.4 | mm | 0.88 | printed | Table XII |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- Object: the table is printed for a distant object, so it is at infinity here. In use the screen is
  a few meters or less away, and there is cooling liquid and the glass of the tube before the
  picture; neither is in the table. So the last thickness is only the paraxial focus.
- The focal length comes out 0.8 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
