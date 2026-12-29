# Projection television lens, 100 mm F/1.3, figure 1

- lens: US4778264A/figure-1
- source: US4778264A
- example: Tables II and III, FIG. 1, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.3
- half_field_deg: 27
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a television that throws the picture of a small tube on a large screen, by Fuji Photo
Optical. It has six lenses in three groups. Glass lenses in the middle do most of the work, so that
heat hardly changes the focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The aspheres of the patent are z = a_1 y² + a_2 y⁴ + ... without a sphere term. So the radius is 1
  / (2 a_1) and K is -1, which gives exactly that shape.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.887 | 3.5 | 1.492/57.2 | asphere |
| 2 | 177.1 | 107.65 | air |  |
| 3 | 71.54 | 25 | 1.623/60.3 |  |
| 4 | -143.81 | 2.5 | 1.678/32.2 |  |
| 5 | 139.41 | 0.8 | air |  |
| 6 | 92.67 | 16.5 | 1.518/64.0 |  |
| 7 | -257.11 | 2 | air |  |
| 8 | infinity | 2.5 | 1.492/57.2 |  |
| 9 | -963.187 | 54.65 | air | asphere |
| 10 | -50.3048 | 4 | 1.492/57.2 | asphere |
| 11 | infinity | 3.40225 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | -8.602E-08 | -1.6183E-11 | -9.0629E-16 | -1.4306E-19 |
| 9 | -1 | 8.502E-07 | 1.047E-11 | 7.0244E-14 | -1.3909E-17 |
| 10 | -1 | -2.3211E-06 | 4.9388E-10 | -3.4879E-13 | -1.1994E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Last thickness: calculated for a screen at infinity and air behind the lens. The patent does not
  print the distance to the tube.
- The table was read by an AI from the text of the patent and traced before it was taken.
