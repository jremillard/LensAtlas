# Projection lens for a television tube, 102.6 mm, F/1.13

- lens: US4697892A/table-5
- source: US4697892A
- example: Table V, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 102.6
- f_number: 1.13
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for projection television, by U.S. Precision Lens. It throws the picture of a bright
one-color tube on a screen. The front lens stands far from the rest, so that a mirror can fold the
path between them. The strong middle group and the negative lens at the tube are mostly of acrylic.
The table runs from the screen to the tube.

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
| 1 | 387.282 | 9.105 | 1.491 / 57.2 |  |
| 2 | 3076.051 | 122 | air | asphere |
| 3 | 63.686 | 22.346 | 1.491 / 57.2 | asphere |
| 4 | 308.432 | 3.702 | air |  |
| 5 | 117.49 | 13.067 | 1.491 / 57.2 |  |
| 6 | -421.744 | 56.049 | air | asphere |
| 7 | -45.332 | 2 | 1.491 / 57.2 | asphere |
| 8 | -725.992 | 4.647977 | air | asphere |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.326 | 1.31E-07 | -1.47E-11 | 3.6E-15 | -1.49E-19 |
| 3 | 0.01 | -8.61E-08 | -3.41E-11 | 6.93E-15 | -4.18E-18 |
| 6 | 0.01 | 4.01E-07 | 9.31E-11 | -5.68E-14 | 1.2E-17 |
| 7 | 0.01 | -3.62E-06 | 3.01E-09 | -1.23E-12 | 1.02E-16 |
| 8 | 0.01 | -5.35E-07 | 6.69E-10 | -2.22E-13 | 3.59E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 102.6 | mm | 1.23 | printed | Table V |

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
