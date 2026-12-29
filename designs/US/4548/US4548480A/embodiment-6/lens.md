# Projection television lens 96.92 mm f/0.89 with three lenses and a curved tube face

- lens: US4548480A/embodiment-6
- source: US4548480A
- example: embodiment 6, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 96.92
- f_number: 0.89
- half_field_deg: 27.0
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
- Half field: 27 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.266 | 24 | 1.491 / 57.2 | asphere |
| 2 | 8041.5 | 56.21 | air | asphere |
| 3 | 107.784 | 17.19 | 1.589 / 61 |  |
| 4 | -162.452 | 38.46 | air |  |
| 5 | -66.324 | 4 | 1.491 / 57.2 | asphere |
| 6 | 192.269 | 7.02 | air | asphere |
| 7 | infinity | 11.3 | 1.507 / 57.5 | glass face of the tube |
| 8 | -2350 | -12.06582 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.76622E-07 | -1.52745E-11 | -1.90966E-14 | -1.06965E-19 |
| 2 | 0 | 9.12985E-08 | -1.04358E-11 | -1.53427E-14 | 2.94458E-18 |
| 5 | 0 | -6.41927E-06 | 3.34918E-09 | -5.65787E-13 | 1.6524E-17 |
| 6 | 0 | -2.36123E-06 | 4.83295E-10 | 1.30169E-13 | -4.39349E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 96.92 | mm | 0.388 | printed | embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length and f-number are printed for an object at infinity. The focus then lies almost on the
  last lens surface. In use the screen is near and the focus moves back to the tube.
- The last glass is the face of the tube. Its curved inner side carries the phosphor.
- The table was read by an AI from the text of the patent and traced before it was taken.
