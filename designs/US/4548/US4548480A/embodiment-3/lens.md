# Projection television lens 117.55 mm f/1.07 with three lenses

- lens: US4548480A/embodiment-3
- source: US4548480A
- example: embodiment 3, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 117.55
- f_number: 1.07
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
| 1 | 98.31 | 19.85 | 1.491 / 57.2 | asphere |
| 2 | 21997.6 | 83.08 | air | asphere |
| 3 | 113.758 | 14.39 | 1.589 / 61 |  |
| 4 | -245.108 | 48.41 | air |  |
| 5 | -55.356 | 3.9 | 1.491 / 57.2 | asphere |
| 6 | 830.755 | 0.5848002 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.025983 | -1.6706E-07 | -1.4185E-11 | -8.1843E-15 | 1.352E-18 |
| 2 | 1793.1 | -5.8324E-08 | 1.4525E-11 | -5.727E-15 | 8.1474E-19 |
| 5 | 0.021057 | -7.4476E-07 | 3.353E-10 | 1.0335E-13 | 1.5508E-17 |
| 6 | -53.698 | -1.265E-07 | -3.9947E-11 | 2.3473E-14 | -1.1189E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 117.55 | mm | 0.47 | printed | embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length and f-number are printed for an object at infinity. The focus then lies almost on the
  last lens surface. In use the screen is near and the focus moves back to the tube.
- The conic constant of surface 6 is printed as "-5.3698 x 10", so it is -53.698.
- The table was read by an AI from the text of the patent and traced before it was taken.
