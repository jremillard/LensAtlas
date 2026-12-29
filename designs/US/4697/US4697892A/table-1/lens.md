# Projection lens for a television tube, 101.1 mm, F/1

- lens: US4697892A/table-1
- source: US4697892A
- example: Table I, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 101.1
- f_number: 1.0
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
| 1 | infinity | 9.1 | 1.491 / 57.2 |  |
| 2 | -613.41 | 122 | air | asphere |
| 3 | 69.79 | 26.04 | 1.491 / 57.2 |  |
| 4 | 233.67 | 2.06 | air | asphere |
| 5 | 117.08 | 18 | 1.491 / 57.2 | asphere |
| 6 | -232.1 | 61.98 | air |  |
| 7 | -51.79 | 2 | 1.491 / 57.2 | asphere |
| 8 | infinity | 2.038704 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.326 | 1.25E-07 | -1.9E-11 | 4.97E-15 | -3.99E-19 |
| 4 | -0.01 | 4.03E-07 | 1.16E-10 | -1.8E-14 | 5.95E-18 |
| 5 | 0.01 | -6.48E-09 | -1.15E-11 | 1.41E-14 | -2.49E-18 |
| 7 | 0.01 | -4.06E-06 | 2.1E-09 | -4.4E-13 | -1.06E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 101.1 | mm | 1.21 | printed | Table I |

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
