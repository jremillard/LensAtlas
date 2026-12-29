# Projection lens for a television tube, 133.2 mm, F/1

- lens: US4697892A/table-7
- source: US4697892A
- example: Table VII, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 133.2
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
| 1 | 175.713 | 13 | 1.491 / 57.2 | asphere |
| 2 | 464.585 | 79.614 | air |  |
| 3 | 85.923 | 28.95 | 1.491 / 57.2 |  |
| 4 | -4411.9 | 39.721 | air | asphere |
| 5 | 78.041 | 9.788 | 1.5161 / 80.0 |  |
| 6 | 159.04 | 6.408 | air |  |
| 7 | infinity | 5 | 1.491 / 57.2 |  |
| 8 | 1352.187 | 27.319 | air | asphere |
| 9 | -50.861 | 3 | 1.491 / 57.2 | asphere |
| 10 | infinity | 8.526075 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.01 | -7.48E-08 | -4.12E-12 | -5.56E-16 | 2.91E-20 |
| 4 | 0.01 | -9.3E-08 | 1.94E-11 | -1.57E-15 | 1.08E-19 |
| 8 | 0.01 | 7.22E-07 | -2.45E-10 | 1.76E-13 | -5.59E-17 |
| 9 | 0.01 | 9.77E-07 | -4.23E-10 | 1.82E-13 | 3E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 133.2 | mm | 1.6 | printed | Table VII |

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
