# Projection television lens 114.85 mm f/1.09 with three lenses

- lens: US4548480A/embodiment-4
- source: US4548480A
- example: embodiment 4, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 114.85
- f_number: 1.09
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
| 1 | 118.573 | 16.4 | 1.491 / 57.2 | asphere |
| 2 | -1464.5 | 78.22 | air |  |
| 3 | 131.594 | 15.77 | 1.589 / 61 |  |
| 4 | -189.998 | 58.88 | air |  |
| 5 | -55.092 | 4 | 1.491 / 57.2 | asphere |
| 6 | 539.375 | -1.005716 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.8904E-07 | 1.5789E-12 | -5.8118E-15 | 2.9601E-19 |
| 5 | 0 | -3.6405E-07 | -4.3471E-10 | 3.4239E-13 | -1.1332E-17 |
| 6 | 0 | 0 | 0 | -7.354E-14 | 2.0291E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 114.85 | mm | 0.459 | printed | embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length and f-number are printed for an object at infinity. The focus then lies almost on the
  last lens surface. In use the screen is near and the focus moves back to the tube.
- The table was read by an AI from the text of the patent and traced before it was taken.
