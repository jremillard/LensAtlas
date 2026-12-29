# Projection lens for a television tube, 104.3 mm, F/1.1

- lens: US4697892A/table-11
- source: US4697892A
- example: Table XI, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 104.3
- f_number: 1.1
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
| 1 | 319.058 | 9.104 | 1.491 / 57.2 |  |
| 2 | 1175.302 | 122 | air | asphere |
| 3 | 63.931 | 20.712 | 1.491 / 57.2 | asphere |
| 4 | 257.432 | 0.2 | air |  |
| 5 | 114.519 | 12.406 | 1.491 / 57.2 |  |
| 6 | -781.546 | 27.255 | air | asphere |
| 7 | infinity | 5 | 1.491 / 57.2 |  |
| 8 | -609.533 | 29.426 | air | asphere |
| 9 | -49.37 | 2 | 1.491 / 57.2 | asphere |
| 10 | infinity | 5.558544 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.326 | 1.04E-07 | -1.25E-11 | 3.98E-15 | -3.54E-19 |
| 3 | 0.01 | -9.08E-08 | -3.05E-11 | 3.92E-15 | -3.1E-18 |
| 6 | 0.01 | 2.23E-07 | 9.48E-11 | -4.75E-14 | 8.94E-18 |
| 8 | 0 | 2.96E-07 | 2.18E-10 | -1.19E-13 | 1.46E-17 |
| 9 | 0 | -3.54E-06 | 2.81E-09 | -1.67E-12 | 4.07E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 104.3 | mm | 1.25 | printed | Table XI |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- Surface 6: the patent prints F = +0.475E-13. The nearly equal lens of Table X has -0.475E-13, and
  with the minus sign the path difference on the axis falls from 35 to about 2 wavelengths. So the
  plus sign is a misprint.
- Object: the table is printed for a distant object, so it is at infinity here. In use the screen is
  a few meters or less away, and there is cooling liquid and the glass of the tube before the
  picture; neither is in the table. So the last thickness is only the paraxial focus.
- The focal length comes out 0.8 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
