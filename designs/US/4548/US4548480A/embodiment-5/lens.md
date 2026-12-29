# Projection television lens 115.5 mm f/1.09 with three lenses

- lens: US4548480A/embodiment-5
- source: US4548480A
- example: embodiment 5, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 115.5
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
| 1 | 116.822 | 15 | 1.491 / 57.2 | asphere |
| 2 | -2690 | 79.8 | air |  |
| 3 | 121.536 | 16.5 | 1.589 / 61 |  |
| 4 | -188.77 | 55.3 | air |  |
| 5 | -54.228 | 4 | 1.491 / 57.2 | asphere |
| 6 | 551.979 | 1.393478 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.8173E-07 | -1.3921E-12 | -7.7772E-15 | 6.5049E-19 |
| 5 | 0 | -8.1474E-07 | 3.4278E-10 | -2.2008E-13 | 1.4414E-16 |
| 6 | 0 | 0 | 0 | -8.6139E-14 | 2.6743E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 115.5 | mm | 0.462 | printed | embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length and f-number are printed for an object at infinity. The focus then lies almost on the
  last lens surface. In use the screen is near and the focus moves back to the tube.
- The table was read by an AI from the text of the patent and traced before it was taken.
