# Projection lens of three elements for a television tube, 300 mm, F/2.4

- lens: US4163604A/table-1
- source: US4163604A
- example: Table I, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 2.4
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
| 1 | 147.7 | 29.7 | 1.491 / 57.2 |  |
| 2 | -181.5 | 34.1 | air | asphere |
| 3 | -70.9 | 4 | 1.562 / 35.0 | asphere |
| 4 | 225.1 | 55.9 | air |  |
| 5 | 123.1 | 26.8 | 1.491 / 57.2 | asphere |
| 6 | -221.5 | 243.4187 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 is acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1 | 2.03E-07 | -1.27E-11 | 1.29E-16 | 2.56E-20 |
| 3 | -1 | 8.96E-07 | -9.61E-11 | -2.12E-15 | 1.01E-18 |
| 5 | -1 | -3.68E-07 | 3.66E-11 | -1.69E-15 | -1.55E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 2.5 | printed | text in front of Table I |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The claims print an equivalent focal length of essentially 299 mm for the same tables.
- K is -1 for all aspheres, as the text says. D, E, F and G belong to r to the power 4, 6, 8 and 10.
- Surface 5: the patent prints D = +0.368E-06, here and in claim 4. The other four lenses, which are
  nearly the same, have -0.366E-06. With the minus sign the path difference on the axis falls from
  2200 to 17 wavelengths, so the sign is a misprint.
- The table was read by an AI from the text of the patent and traced before it was taken.
