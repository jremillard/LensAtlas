# Projection lens for a television tube, 102.8 mm, F/1

- lens: US4697892A/table-4
- source: US4697892A
- example: Table IV, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 102.8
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
| 2 | -491.74 | 122 | air | asphere |
| 3 | 68.16 | 26.04 | 1.491 / 57.2 |  |
| 4 | 267.01 | 5.88 | air | asphere |
| 5 | 126.4 | 18 | 1.491 / 57.2 | asphere |
| 6 | -242.22 | 58.04 | air |  |
| 7 | -51.21 | 2 | 1.491 / 57.2 | asphere |
| 8 | infinity | 1.963674 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.326 | 1.14E-07 | -1.97E-11 | 4.96E-15 | -4.21E-19 |
| 4 | -0.01 | 3.8E-07 | 1.21E-10 | -2.12E-14 | 2.73E-18 |
| 5 | -0.01 | -6E-10 | -1.92E-11 | 1.22E-14 | -5.87E-18 |
| 7 | -0.01 | -4.27E-06 | 2.14E-09 | -4.57E-13 | 6.09E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 102.8 | mm | 1.23 | printed | Table IV |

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
