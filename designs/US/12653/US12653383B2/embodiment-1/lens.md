# Small microscope objective for living tissue, 3x NA 0.5, embodiment 1

- lens: US12653383B2/embodiment-1
- source: US12653383B2
- example: Embodiment 1, Table 1, in text.md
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

- Object at a distance of 1.012 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.5 on the side of the specimen.
- Field: not given in the text. The patent says "a field of view of 0.5 mm" at the specimen.
- Image plane: the specimen, in water, at the printed distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.021 | 1.663 | 1.963000 / 24.114 | patent surface 13 |
| 2 | -3.449 | 0.12 | air | patent surface 12 |
| 3 | 2.331 | 1.911 | 1.854779 / 24.799 | patent surface 11 |
| 4 | 0.842 | 1.025 | air | patent surface 10 |
| 5 | -1.712 | 2.5 | 1.755000 / 52.319 | patent surface 9 |
| 6 | -2.074 | 0.119 | air | patent surface 8 |
| 7 | 11.7 | 1.525 | 1.528410 / 76.453 | patent surface 7 |
| 8 | -2.303 | 0.949 | 1.854779 / 24.799 | patent surface 6 |
| 9 | -6.446 | 0.12 | air | patent surface 5 |
| 10 | 5.901 | 2.432 | 1.528410 / 76.453 | patent surface 4 |
| 11 | -10.108 | 1.624 | air | patent surface 3 |
| 12 | 2.562 | 2.503 | 1.891899 / 37.134 | patent surface 2 |
| 13 | infinity | 0.5 | 1.333044 / 55.794 | patent surface 1 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface |  | 0.5 | mm | 0.004 | printed | Table 1, thickness of surface 1 |
| f1 | focal length of the first set of lenses in the patent (its surfaces 2 to 5), f_1/T times the length T = 18 |  | 2.79 | mm | 0.03 | printed | Table 2 |
| f4 | focal length of the fourth set (surfaces 11 to 14 of the patent), f_4/f_1 times f_1 |  | 5.69 | mm | 0.28 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 9 of the patent is printed 2.704 and taken as 2.074.
  With it the picture lies 1.02 behind the last lens (printed 1.012), enlarged 3.00 times as in the
  two other embodiments, and the printed ratios f_2/f_3 = 3.69 and r_9/f_3 = 0.32 follow (3.56 and
  0.32). With 2.704 the picture would lie at 7.1, and the ratios would be 0.32 and 0.04.
- Calculated from the specimen, the picture lies 1.019 behind the last lens, printed is 1.012; it is
  enlarged 3.00 times. The patent prints no magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
