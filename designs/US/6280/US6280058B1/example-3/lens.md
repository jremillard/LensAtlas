# Collector lens for microscope lighting, 4 elements, 18.5 mm

- lens: US6280058B1/example-3
- source: US6280058B1
- example: Example 3, table 3
- type: illumination optics
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The lens right behind the mercury lamp of a microscope with light from above, by Olympus. It gathers
light from a very wide cone, up to about 40 degrees to each side, and sends it on nearly parallel.
One or two aspheric faces keep even the outermost light straight; a weak or negative last part keeps
the colors together.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 11.0001 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/0.8 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -53.4008 | 16.5411 | 1.73844 / 54.68 | element 1 |
| 2 | -12.8851 | 2 | air | asphere |
| 3 | -38.4156 | 8 | 1.63212 / 36.27 | element 2 |
| 4 | -83.6947 | 27 | air |  |
| 5 | 25.5379 | 19 | 1.52191 / 64.14 | element 3 |
| 6 | -27.7365 | 5 | 1.63212 / 36.27 | element 4 |
| 7 | 32.5502 | -4992.965 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.5318 | 4.5023E-06 | -4.6244E-08 | 1.3355E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.51 | mm | 0.05 | printed | table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed last distance is -5000 mm: the light spreads a little, as if it came from a point far
  in front. It depends on tiny differences between the numbers; the paraxial value is used here.
- Traced from the lamp: light that leaves it at 40 degrees leaves the lens within 0.3 degrees of
  parallel.
- The table prints 19.6 mm and -168.15 mm for the two groups. 19.6 mm is the focal length of the
  first lens alone; no split of the lens gives the second number.
- The table was read by an AI from the text of the patent and traced before it was taken.
