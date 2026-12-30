# Microscope condenser, NA 0.9, 13.3 mm

- lens: US6643061B2/example-1
- source: US6643061B2
- example: Example 1 of structure, FIG. 31; also the high-magnification part of example 4
- type: microscope condenser
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

The lens under the stage of a microscope that lights the specimen from below, by Olympus. It works
dry for objectives from 10 times up and also takes the rings for phase contrast.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 10.4 in front of surface 1.
- Entrance pupil diameter 23.9.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.02 | 8.77 | 1.48749 / 70.2 | element 1 |
| 2 | -17.26 | 3.16 | 1.58921 / 41.1 | element 2 |
| 3 | -59.01 | 0.11 | air |  |
| 4 | 21.59 | 8.69 | 1.741 / 52.7 | element 3 |
| 5 | -27.78 | 2.3 | 1.84666 / 23.8 | element 4 |
| 6 | 79.83 | 0.23 | air |  |
| 7 | 8.28 | 6.9 | 1.741 / 52.7 | element 5 |
| 8 | 12.58 | 4.443114 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | in air | 13.28 | mm | 0.02 | printed | text behind the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed last distance reaches the stage, 3.64 mm below the lens. In parallel light the lens
  forms its image 4.44 mm behind it in air: that is the specimen on top of a slide of about 1.2 mm.
- The patent prints 13.28 mm for the focal length here and 13.29 mm for the same lens in example 4.
- The patent moves two half-moon shields near the pupil of this lens. They cut the light on one
  side, so that clear specimens become visible at low magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
