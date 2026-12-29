# Projection television lens, 100 mm F/1.1, figure 4

- lens: US4778264A/figure-4
- source: US4778264A
- example: Tables IV and V, FIG. 4, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.1
- half_field_deg: 27
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a television that throws the picture of a small tube on a large screen, by Fuji Photo
Optical. It has three plastic lenses. The patent shows it as an example of an older lens, whose
focus changes with heat.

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
| 1 | 155.38 | 2.7 | 1.492 | asphere |
| 2 | 185.45 | 138.9 | air |  |
| 3 | 62.41 | 30.9 | 1.492 | asphere |
| 4 | -146.18 | 69.4 | air | asphere |
| 5 | -58.83 | 3 | 1.492 | asphere |
| 6 | infinity | 2.155965 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | -3.1679E-08 | -1.822E-11 | 2.0329E-15 | 9.9295E-20 |
| 3 | -1 | 1.6085E-07 | 4.2009E-11 | -2.3208E-14 | 7.2981E-18 |
| 4 | -1 | 4.0781E-07 | -2.7097E-11 | -1.3936E-14 | 5.9022E-18 |
| 5 | -1 | -4.1541E-06 | 7.9261E-10 | 6.9213E-13 | 8.1224E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Last thickness: calculated for a screen at infinity and air behind the lens. The patent does not
  print the distance to the tube.
- Misprint: the patent prints -4.1541 x 10^-0 for a_2 of surface 5. The exponent must be -6, as in
  the other lens of the patent (-2.3211 x 10^-6): then all rays meet within 0.8.
- The radii of Table IV and the terms a_1 of Table V do not fit each other here (1 / (2 a_1) is
  159.78, 62.08, -141.28 and -59.22). The radii are used, because they give the printed focal length
  of 100; the other numbers give 98.2.
- The table was read by an AI from the text of the patent and traced before it was taken.
