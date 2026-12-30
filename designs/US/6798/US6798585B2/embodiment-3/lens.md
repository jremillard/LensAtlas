# Reference lens for an interferometer, F/0.7, embodiment 3

- lens: US6798585B2/embodiment-3
- source: US6798585B2
- example: Table 3, in text.md
- type: interferometer lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 69.989
- f_number: 0.7
- wavelength_um: 0.6328
- reading: AI

## Description

A lens of a Fizeau interferometer that turns a parallel laser beam (632.8 nm) into a cone, by Fuji.
It tests polished spheres. The last surface has its center in the focus: a part of the light is
reflected there straight back and serves as the reference for the wave from the tested sphere.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 632.8 nm.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 100.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -102.203 | 8.583 | 1.61655 |  |
| 2 | -148.312 | 2.5 | air |  |
| 3 | 843.933 | 11.333 | 1.61655 |  |
| 4 | -438.933 | 1.133 | air |  |
| 5 | 182.767 | 13.667 | 1.61655 |  |
| 6 | 1902.5 | 1.183 | air |  |
| 7 | 79.573 | 18.417 | 1.61655 |  |
| 8 | 249.833 | 1.55 | air |  |
| 9 | 38.41 | 21.84 | 1.61655 |  |
| 10 | 38.328 | 38.328 | air |  |

The number in the material column is the index at 632.8 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 69.989 | mm | 0.28 | printed | Table 3 |
| bf | distance from the last surface to the image |  | 38.328 | mm | 0.153 | printed | Table 3 |

## Printed but not compared

- The spherical aberration curve, the diameters of the surfaces and the total length: see
  [text.md](../text.md).

## Notes

- The last surface is the reference surface. It is a sphere around the focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
