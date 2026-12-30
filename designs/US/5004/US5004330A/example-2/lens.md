# Optical disc lens, 1 elements, 3.9 mm

- lens: US5004330A/example-2
- source: US5004330A
- example: Example 2 in text.md
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- wavelength_um: 0.78
- reading: AI

## Description

An optical disc lens by Hoya Corporation from the patent "Aspherical glass lens element formed by a
low dispersion glass material". It has 1 elements and 2 aspheric surfaces. The focal length is 3.9
mm at f/1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is that of the laser light, about 780 nm; see the notes.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.5. This is on the side of the image.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.4198 | 2.515212 | 1.49211 | element 1, asphere |
| 2 | -6.09722 | 1.8004 | air | asphere |
| 3 | infinity | 1.2 | 1.5735 | cover of the disc |
| 4 | infinity | 3.0284e-06 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.619211 | 1.33364E-03 | -1.31515E-04 | 3.35936E-05 | -8.79883E-06 |
| 2 | -27.284015 | 9.47233E-04 | -2.42074E-04 | -6.75909E-05 | 1.01354E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.0156 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the index of the glass, only that it lies between 1.44 and 1.55. The
  index of 1.4921 was calculated from the printed focal length of 3.9 mm. All four lenses of the
  patent give the same number, and with it and a disc cover of 1.2 mm they are sharp.
- The term A8 of surface 1 is printed as -0.335936E-04. With this sign the lens is not sharp (0.18
  mm focus error at the rim). With +0.335936E-04, the sign that examples 3 and 4 have, it is as
  sharp as the other three. It is corrected here.
- The disc cover (1.2 mm, index 1.5735) and its distance are not in the table. They were added so
  that the lens can be traced as it is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
