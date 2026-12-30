# Collector lens for microscope lighting, 3 elements, 17.4 mm

- lens: US6280058B1/example-4
- source: US6280058B1
- example: Example 4, table 4
- type: illumination optics
- elements: 3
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

- Object at a distance of 13.5 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/0.8 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -59.287 | 23 | 1.62757 / 60.28 | element 1 |
| 2 | -15.6961 | 0.3 | air | asphere |
| 3 | 36.0897 | 16 | 1.49228 / 70.23 | element 2 |
| 4 | -361.7042 | 14.5835 | air |  |
| 5 | -41.19 | 3.5 | 1.63212 / 36.27 | element 3, asphere |
| 6 | 53.5609 | 10063.08 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.5002 | -1.4696E-06 | -9.8802E-10 | 2.028E-13 |
| 5 | -10.2394 | -8.5828E-06 | 1.7712E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.4 | mm | 0.05 | printed | table 4 |
| f1 | focal length of the first group (surfaces 1 to 4) |  | 19.33 | mm | 0.05 | printed | table 4 |
| f2 | focal length of the last lens |  | -36.32 | mm | 0.05 | printed | table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed last distance is 10000 mm: the light runs together a little, toward a point far away.
  It depends on tiny differences between the numbers; the paraxial value is used here.
- Traced from the lamp: light that leaves it at 40 degrees leaves the lens within 0.9 degrees of
  parallel.
- The table was read by an AI from the text of the patent and traced before it was taken.
