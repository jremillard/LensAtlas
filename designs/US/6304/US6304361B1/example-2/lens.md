# Film scanner lens with a turning mirror inside, effective f/5, example 2

- lens: US6304361B1/example-2
- source: US6304361B1
- example: Example 2, Table 2, in text.md
- type: scanner lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.06775
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Minolta for a fast film scanner. A turning mirror stands in the middle of the lens and
moves the picture of the film over a line sensor. The lenses in front of the mirror have one or more
aspheric faces, which keep the picture sharp while the mirror turns. Many cemented lenses of special
glasses bring all colors to the same place, so no color prism is needed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 60 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.06775.
- Field: object heights up to 12.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -240.818 | 5 | 1.80518 / 25.46 | asphere |
| 2 | 21.437 | 11.45 | 1.75450 / 51.57 |  |
| 3 | -38.129 | 1.08 | air |  |
| 4 | -29.793 | 8 | 1.75000 / 25.14 |  |
| 5 | 55.61 | 18 | 1.83350 / 21.00 |  |
| 6 | -45.757 | 0.5 | air |  |
| 7 | 22.246 | 5.98 | 1.83350 / 21.00 |  |
| 8 | 18.766 | 30 | air | asphere |
| 9 | infinity | 13 | air | place of the turning mirror |
| 10 | infinity | 4.5 | air | stop |
| 11 | 22.878 | 10 | 1.61800 / 63.39 |  |
| 12 | -56.332 | 0.1 | air |  |
| 13 | -45.918 | 5 | 1.80835 / 22.60 |  |
| 14 | 21.599 | 16.66 | air |  |
| 15 | 67.906 | 4 | 1.83350 / 21.00 |  |
| 16 | -45.408 | 4.7 | air |  |
| 17 | 27.068 | 12 | 1.61800 / 63.39 |  |
| 18 | -33.007 | 4 | 1.84666 / 23.82 |  |
| 19 | 21.937 | 24.49391 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.10775E-06 | 1.13321E-09 | 4.71194E-12 | -2.04045E-15 |
| 8 | 0 | -3.95937E-07 | -4.00178E-09 | 2.89977E-11 | -8.9723E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio | size of the power of the first cemented lens divided by the power of the group in front of the mirror |  | 1.249 |  | 0.006996 | printed | table 6, condition 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The mirror turns by up to 6.1 degrees to scan the film. It is drawn unfolded as a flat place
  without effect, so all distances are positive.
- Printed: ratio of the power of the first cemented lens to the power of the whole group in front of
  the mirror, 1.249 without its sign (table 6). The table gives 1.250.
- Aperture: calculated from the printed effective F-number 5 on the side of the sensor and the
  magnification of the table.
- Field: not printed. A film of 24 mm width is a guess that fits: up to 12 mm object height the
  picture is sharp, farther out it gets worse.
- The magnification is not printed. The table gives -0.6775, with the image 24.49 mm behind the last
  surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
