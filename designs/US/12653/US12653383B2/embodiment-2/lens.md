# Small microscope objective for living tissue, 3x NA 0.5, embodiment 2

- lens: US12653383B2/embodiment-2
- source: US12653383B2
- example: Embodiment 2, Table 3, in text.md
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.5
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope lens by Anhui Dendrite Medical Equipment that is put on living tissue, with water
between, from the patent "Biological body imaging system and optical inspection device". It is about
two centimeters long.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.56 nm).
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at a distance of 1 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.5 on the side of the specimen.
- Field: not given in the text. The patent says "a field of view of 0.5 mm" at the specimen.
- Image plane: the specimen, in water, at the printed distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.436 | 1.598 | 2.003300 / 28.273 | patent surface 13 |
| 2 | -3.397 | 1.61 | air | patent surface 12 |
| 3 | 1.933 | 1.161 | 1.89286 / 20.362 | patent surface 11 |
| 4 | 0.919 | 1.111 | air | patent surface 10 |
| 5 | -1.796 | 2.509 | 1.618000 / 63.334 | patent surface 9 |
| 6 | -2.042 | 0.139 | air | patent surface 8 |
| 7 | 14.931 | 1.619 | 1.497003 / 81.138 | patent surface 7 |
| 8 | -2.31 | 0.946 | 1.854779 / 24.799 | patent surface 6 |
| 9 | -5.98 | 0.118 | air | patent surface 5 |
| 10 | 7.354 | 1.581 | 1.595220 / 67.736 | patent surface 4 |
| 11 | -12.587 | 0.12 | air | patent surface 3 |
| 12 | 3.774 | 2.5 | 1.816000 / 46.621 | patent surface 2 |
| 13 | infinity | 1.994 | 1.333044 / 55.794 | patent surface 1 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface |  | 1.994 | mm | 0.006 | printed | Table 3, thickness of surface 1 |
| f1 | focal length of the first set of lenses in the patent (its surfaces 2 to 5), f_1/T times the length T = 18 |  | 3.114 | mm | 0.03 | printed | Table 4 |
| f4 | focal length of the fourth set (surfaces 11 to 14 of the patent), f_4/f_1 times f_1 |  | 6.66 | mm | 0.28 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated from the specimen, the picture lies 1.033 behind the last lens, printed is 1; it is
  enlarged 2.99 times. The patent prints no magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
