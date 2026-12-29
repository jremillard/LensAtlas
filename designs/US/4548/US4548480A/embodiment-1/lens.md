# Projection television lens 140.02 mm f/1.01 with three lenses

- lens: US4548480A/embodiment-1
- source: US4548480A
- example: embodiment 1, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 140.02
- f_number: 1.01
- half_field_deg: 23.3
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projection television set, by Matsushita. It enlarges the picture of a small, very
bright picture tube onto a screen. Two plastic lenses with aspheric surfaces and one glass lens
between them make the focus hardly move when the set gets warm. The table runs from the screen to
the tube.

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
- Half field: 23.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 147.505 | 22.83 | 1.491 / 57.2 | asphere |
| 2 | -768.89 | 103.4 | air |  |
| 3 | 149.949 | 23.06 | 1.589 / 61 |  |
| 4 | -224.496 | 60.42 | air |  |
| 5 | -68.655 | 6.9 | 1.491 / 57.2 | asphere |
| 6 | -3379.868 | -2.421896 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.15934 | -1.1823E-07 | 9.199E-12 | -3.3846E-15 | 2.6734E-19 |
| 5 | -6.33e-05 | -1.6693E-11 | 2.8769E-14 | 4.6312E-18 | 4E-18 |
| 6 | 2452 | 1.8603E-06 | -1.0821E-09 | 2.6821E-13 | -2.6E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 140.02 | mm | 0.56 | printed | embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length and f-number are printed for an object at infinity. The focus then lies almost on the
  last lens surface. In use the screen is near and the focus moves back to the tube.
- The table was read by an AI from the text of the patent and traced before it was taken.
