# Projection lens for a television tube, 56.5 mm, F/1.4

- lens: US4697892A/table-15
- source: US4697892A
- example: Table XV, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 56.5
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for projection television, by U.S. Precision Lens. It throws the picture of a bright
one-color tube on a screen. The front lens stands far from the rest, so that a mirror can fold the
path between them. The strong middle group and the negative lens at the tube are mostly of acrylic.
The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 768.55 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.183 | 7.287 | 1.491 / 57.2 |  |
| 2 | 336.795 | 62 | air | asphere |
| 3 | 39.019 | 9.631 | 1.491 / 57.2 |  |
| 4 | 87.6 | 1.379 | air | asphere |
| 5 | 82.01 | 10.327 | 1.491 / 57.2 |  |
| 6 | -89.817 | 39.714 | air | asphere |
| 7 | -27.17 | 2 | 1.491 / 57.2 | asphere |
| 8 | 410.441 | 0 | air | asphere |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.326 | 8.05E-07 | -1.55E-10 | 2.12E-13 | -1.48E-17 |
| 4 | 0.01 | 2.02E-06 | 1.52E-09 | -9.2E-13 | 1.04E-15 |
| 6 | -0.01 | 5.58E-07 | 2.03E-12 | -2.37E-13 | 1.67E-17 |
| 7 | 0.01 | -1.91E-05 | 3.69E-08 | -1.74E-11 | -9.76E-15 |
| 8 | 0.01 | -1.17E-05 | 1.76E-08 | -1.18E-11 | 2.82E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.5 | mm | 0.68 | printed | Table XV |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, where the phosphor of the tube is.
- The focal length comes out 0.8 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
