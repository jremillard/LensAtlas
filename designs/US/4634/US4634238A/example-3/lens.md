# Projection television lens of three plastic lenses, 100 mm F/1.1, example 3

- lens: US4634238A/example-3
- source: US4634238A
- example: Example 3, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.0
- f_number: 1.1
- half_field_deg: 27.0
- wavelength_um: 0.5876
- reading: AI

## Description

A lens that throws the picture of a cathode ray tube on a big screen, by Fuji Photo Optical. It has
only three plastic lenses: a weak bent one on the side of the screen, a strong one, and one close to
the tube that flattens the field. The patent scales all examples to a focal length of 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent gives the aspheres as z = a1 y² + a2 y⁴ + a3 y⁶ + a4 y⁸ + a5 y¹⁰. The first term is a
  parabola, which is the same as a conic with K = -1 and the radius 1/(2 a1).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 155.409816 | 2.7 | 1.492 | asphere |
| 2 | 155.41 | 139 | air |  |
| 3 | 66.7334 | 30.9 | 1.492 | asphere |
| 4 | -137.722077 | 77.2 | air | asphere |
| 5 | -61.580147 | 3 | 1.492 | asphere |
| 6 | infinity | 2.235271 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | -6.1752E-08 | -1.4254E-11 | 9.1127E-16 | 3.8428E-20 |
| 3 | -1 | 1.2854E-07 | -1.117E-11 | -1.459E-15 | 1.2194E-18 |
| 4 | -1 | 3.5303E-07 | -7.0666E-11 | 1.4005E-14 | -9.1001E-19 |
| 5 | -1 | -2.581E-06 | -1.2255E-09 | 1.5124E-12 | -7.2027E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radii of the four aspheres are calculated from the coefficient a1, which has more digits than
  the printed radius. Both agree within 0.1 %.
- Object: the patent does not print the distance of the screen or the magnification. The lens is
  given here for a far object. In use the tube is moved back for the real distance.
- The gap to the tube is not printed either.
- The table was read by an AI from the text of the patent and traced before it was taken.
