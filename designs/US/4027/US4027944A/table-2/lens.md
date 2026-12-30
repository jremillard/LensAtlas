# US4027944A: illuminator for a fluorescence microscope

- lens: US4027944A/table-2
- source: US4027944A
- example: Table II, in text.md
- type: microscope illuminator
- elements: 3
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A movable meniscus lens with one aspheric surface and two fixed lenses throw the picture of an arc
lamp onto the back opening of a microscope objective. The iris in between limits the lit field.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 33 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.1. The patent does not print one.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.8 | 6 | 1.523 / 58.6 |  |
| 2 | -12.9 | 12 | air | stop, asphere |
| 3 | infinity | 139.52 | air | iris |
| 4 | -37.73 | 4 | 1.517 / 64.5 |  |
| 5 | 135.98 | 19.2 | air |  |
| 6 | 32.78 | 3 | 1.617 / 36.6 |  |
| 7 | 114.83 | 126 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance of the image of the lamp behind surface 7 | lamp at 33 mm, the end of its range | 126 | mm | 1.5 | printed | table, S4 + T4 + S5 + S6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the radii of the first lens are printed as 42.8 and 12.90, without minus signs. The text
  calls the lens a positive meniscus. That is only so if both are negative, and only then is there
  an image of the lamp.
- Misprint: the description prints the conic constant as k = 1, for a formula with (k + 1). Claim 2
  prints -1. With +1 the light through the lens misses the image by far; with -1, a paraboloid as in
  US3997246A of the same maker, the lens works, so -1 is used.
- The lamp can be moved from 13 to 33 mm in front of the first lens, and its distance to the iris
  stays 45 mm + 6 mm. The light is sharp at the objective only with the lamp near 33 mm.
- An exciter filter 3 mm thick can stand in the last space. It is left out here; it would move the
  image by about 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
