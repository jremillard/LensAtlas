# Film scanner lens with a turning mirror inside, effective f/5, example 1

- lens: US6304361B1/example-1
- source: US6304361B1
- example: Example 1, Table 1, in text.md
- type: scanner lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.06725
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
- Stop: surface 13.
- Numerical aperture at the object 0.06725.
- Field: object heights up to 12.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.576 | 2.65 | 1.83350 / 21.00 | asphere |
| 2 | 22.979 | 11 | 1.61800 / 63.39 |  |
| 3 | 420.339 | 12.77 | air |  |
| 4 | -34.515 | 5 | 1.74000 / 31.72 |  |
| 5 | 104.986 | 10.52 | 1.83350 / 21.00 |  |
| 6 | -48.372 | 0.5 | air |  |
| 7 | 46.457 | 15 | 1.61800 / 63.39 |  |
| 8 | -72.814 | 3 | 1.74000 / 31.72 |  |
| 9 | -178.064 | 0.5 | air |  |
| 10 | 27.377 | 8 | 1.83350 / 21.00 |  |
| 11 | 18.639 | 30 | air |  |
| 12 | infinity | 13 | air | place of the turning mirror |
| 13 | infinity | 4.5 | air | stop |
| 14 | 20.912 | 4.17 | 1.61800 / 63.39 |  |
| 15 | -536.294 | 0.1 | air |  |
| 16 | -191.577 | 5 | 1.84666 / 23.82 |  |
| 17 | 19.281 | 13.03 | air |  |
| 18 | 42.432 | 4.59 | 1.83350 / 21.00 |  |
| 19 | -49.886 | 3.12 | air |  |
| 20 | 21.569 | 5.52 | 1.61800 / 63.39 |  |
| 21 | -35.523 | 4 | 1.75000 / 25.14 |  |
| 22 | 15.203 | 34.04039 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.03015E-07 | 1.58047E-09 | -3.18245E-12 | 5.67954E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio | size of the power of the first cemented lens divided by the power of the group in front of the mirror |  | 0.098 |  | 0.002392 | printed | table 6, condition 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A4 of surface 1 is printed as 1.03015 x 10^-4. This destroys the picture completely. With 1.03015
  x 10^-7 the picture is sharp (0.001 mm on the axis, 0.005 mm at 12 mm object height), with -6 or
  -5 as exponent it is not. The corrected number is in the table.
- The mirror turns by up to 6.1 degrees to scan the film. It is drawn unfolded as a flat place
  without effect, so all distances are positive.
- Printed: ratio of the power of the first cemented lens to the power of the whole group in front of
  the mirror, 0.098 without its sign (table 6). The table gives 0.098.
- Aperture: calculated from the printed effective F-number 5 on the side of the sensor and the
  magnification of the table.
- Field: not printed. A film of 24 mm width is a guess that fits: up to 12 mm object height the
  picture is sharp, farther out it gets worse.
- The magnification is not printed. The table gives -0.6725, with the image 34.04 mm behind the last
  surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
