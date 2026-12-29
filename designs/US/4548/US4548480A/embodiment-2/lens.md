# Projection television lens 116.89 mm f/1.07 with three lenses

- lens: US4548480A/embodiment-2
- source: US4548480A
- example: embodiment 2, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 116.89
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
| 1 | 97.656 | 19.39 | 1.491 / 57.2 | asphere |
| 2 | -4804.913 | 86.02 | air | asphere |
| 3 | 115.067 | 14.39 | 1.589 / 61 |  |
| 4 | -273.293 | 49.15 | air |  |
| 5 | -55.849 | 4 | 1.491 / 57.2 | asphere |
| 6 | 507.712 | -2.260721 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.6326E-07 | -1.3586E-11 | -7.7066E-15 | 1.3647E-18 |
| 2 | 0 | -5.4613E-08 | 1.4308E-11 | -5.8274E-15 | 9.3074E-19 |
| 5 | 0 | -3.7667E-07 | 2.2573E-10 | 8.3169E-14 | 1.7814E-17 |
| 6 | 0 | -1.113E-07 | -4.0357E-11 | 2.337E-14 | -3.462E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 116.89 | mm | 0.468 | printed | embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length and f-number are printed for an object at infinity. The focus then lies almost on the
  last lens surface. In use the screen is near and the focus moves back to the tube.
- The table was read by an AI from the text of the patent and traced before it was taken.
