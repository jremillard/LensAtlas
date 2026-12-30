# Dot projector lens, 3 lenses, 4.4799 mm

- lens: US10996447B2/embodiment-3
- source: US10996447B2
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.4799
- wavelength_um: 0.94
- reading: AI

## Description

A small infrared projection lens for phones, by AAC Optics, from the patent "Projection lens". It
throws the pattern of a flat laser chip on the scene for depth sensing. The table starts at the
laser chip; the light leaves the lens nearly parallel. All lens faces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 0.94 um, calculated from the printed focal lengths of the lenses. The Abbe
  number is the printed one, for the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.506 from surface 1.
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.8 for drawings.
- Field: object heights up to 0.5.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.962418 | 0.484 | 1.6337 / 20.41 | asphere |
| 2 | 4.433624 | 0.936 | air | asphere |
| 3 | -0.96607 | 0.216 | 1.9638 / 21.00 | asphere |
| 4 | 11.10019 | 0.836 | air | asphere |
| 5 | -2.96312 | 0.488 | 1.9638 / 21.00 | asphere |
| 6 | -1.22862 | 399.744 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.3022 | 7.0854E-01 | -9.3961E-01 | -1.2096E+00 | 1.2898E+01 | -3.4832E+01 | 4.5418E+01 | -2.75E+01 |
| 2 | 32.459 | -1.3635E-01 | 4.774E-01 | -7.0429E+00 | 3.6605E+01 | -9.6541E+01 | 1.205E+02 | -5.9888E+01 |
| 3 | -18.394 | -3.7623E+00 | 1.9675E+01 | 2.1081E+01 | -4.3275E+03 | 6.2773E+04 | -3.8771E+05 | 8.9565E+05 |
| 4 | -89.439 | -4.2017E-01 | 5.1486E+00 | -1.5594E+01 | -4.2869E+02 | 6.5444E+03 | -3.5121E+04 | 6.6734E+04 |
| 5 | -9.4067 | -4.1194E-02 | 6.0217E-02 | -2.7462E-01 | 1.6378E+00 | -3.8851E+00 | 4.4619E+00 | -1.9172E+00 |
| 6 | -0.30445 | -3.2066E-03 | -1.0813E-01 | 7.2442E-01 | -2.5574E+00 | 5.0877E+00 | -5.1876E+00 | 2.172E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4799 | mm | 0.018 | printed | Table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the drawings of the patent are for 925, 940 and 955 nm, but the table prints indices
  at the d line (1.6614, 1.7555, 2.0050). The printed focal lengths of the three lenses do not fit
  these. In all examples they give 1.6337 for 1.6614, 1.9638 for 2.0050. These calculated indices
  are used here. With them the printed focal length comes out, and the lens is sharp with the laser
  chip at the printed distance.
- The patent prints no numerical aperture and no stop. The picture height ("full-field image
  height") of 0.5 mm is taken as the half size of the laser chip.
- The table was read by an AI from the text of the patent and traced before it was taken.
