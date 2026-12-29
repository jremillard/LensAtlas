# Projection lens of three elements for a television tube, 300 mm, F/1.7

- lens: US4163604A/table-5
- source: US4163604A
- example: Table V, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 1.7
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of only three elements for throwing the picture of a television tube on a screen, by U.S.
Precision Lens. Each element has one aspheric surface, and two or all three are of acrylic.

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
| 1 | 186.8 | 39.5 | 1.491 / 57.2 |  |
| 2 | -188.9 | 39.8 | air | asphere |
| 3 | -74.5 | 4 | 1.562 / 35.0 | asphere |
| 4 | 208.4 | 53 | air |  |
| 5 | 126.1 | 46.4 | 1.491 / 57.2 | asphere |
| 6 | -169.7 | 250.0178 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 is acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1 | 1.68E-07 | -8.08E-12 | 2.01E-17 | 1.1E-20 |
| 3 | -1 | 8.14E-07 | -9.2E-11 | 1.32E-15 | 4.6E-19 |
| 5 | -1 | -3.66E-07 | 3.34E-11 | -1.02E-15 | -5.49E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 2.5 | printed | text in front of Table I |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The claims print an equivalent focal length of essentially 299 mm for the same tables.
- K is -1 for all aspheres, as the text says. D, E, F and G belong to r to the power 4, 6, 8 and 10.
- The outermost rays of the full aperture on the axis miss the common focus by far. Up to 85 % of
  the aperture they meet well.
- The table was read by an AI from the text of the patent and traced before it was taken.
