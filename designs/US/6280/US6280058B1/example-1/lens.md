# Collector lens for microscope lighting, 4 elements, 17.6 mm

- lens: US6280058B1/example-1
- source: US6280058B1
- example: Example 1, table 1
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

- Object at a distance of 14 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/0.8 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -47.0729 | 12.9515 | 1.79748 / 50 | element 1 |
| 2 | -17.5066 | 0.2 | air | asphere |
| 3 | -76.0179 | 9.6778 | 1.49228 / 70.23 | element 2 |
| 4 | -33.6183 | 0.3 | air |  |
| 5 | 29.8272 | 15.9968 | 1.52191 / 64.14 | element 3 |
| 6 | -112.8286 | 3.5 | air |  |
| 7 | -57.8565 | 3 | 1.60619 / 39.29 | element 4 |
| 8 | 30.1125 | 1213.223 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.3326 | 4.0808E-06 | -2.5421E-08 | 5.4149E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.6 | mm | 0.05 | printed | table 1 |
| f1 | focal length of the first group (surfaces 1 to 6) |  | 17.1 | mm | 0.05 | printed | table 1 |
| f2 | focal length of the last lens |  | -32.26 | mm | 0.05 | printed | table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed last distance is 1200 mm: the light runs together a little, toward a point far away.
  It depends on tiny differences between the numbers; the paraxial value is used here.
- Traced from the lamp: light that leaves it at 40 degrees leaves the lens within 0.2 degrees of
  parallel.
- Table 2 of the text repeats table 1 number for number. So example 2 is missing.
- The table was read by an AI from the text of the patent and traced before it was taken.
