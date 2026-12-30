# Reference lens for an interferometer, F/0.6, embodiment 1

- lens: US6798585B2/embodiment-1
- source: US6798585B2
- example: Table 1, in text.md
- type: interferometer lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 59.99
- f_number: 0.6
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
| 1 | -86.207 | 11 | 1.77861 |  |
| 2 | -270.28 | 6.5 | air |  |
| 3 | -1040.1 | 15.5 | 1.77861 |  |
| 4 | -154.41 | 5.5 | air |  |
| 5 | -293.92 | 9.4 | 1.77861 |  |
| 6 | -205.75 | 4.75 | air |  |
| 7 | 121.35 | 15 | 1.77861 |  |
| 8 | 249.55 | 1.5 | air |  |
| 9 | 74.513 | 21 | 1.77861 |  |
| 10 | 146.8 | 2.5 | air |  |
| 11 | 37.453 | 16.82 | 1.77861 |  |
| 12 | 36.429 | 36.429 | air |  |

The number in the material column is the index at 632.8 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 59.99 | mm | 0.24 | printed | Table 1 |
| bf | distance from the last surface to the image |  | 36.429 | mm | 0.146 | printed | Table 1 |

## Printed but not compared

- The spherical aberration curve, the diameters of the surfaces and the total length: see
  [text.md](../text.md).

## Notes

- The last surface is the reference surface. It is a sphere around the focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
