# Dot projector lens, 3 lenses, 4.4716 mm

- lens: US10996447B2/embodiment-2
- source: US10996447B2
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.4716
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

- Object at a distance of 0.45 from surface 1.
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.8 for drawings.
- Field: object heights up to 0.5.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.840424 | 0.566 | 1.6337 / 20.41 | asphere |
| 2 | 3.753803 | 0.749 | air | asphere |
| 3 | -0.76958 | 0.245 | 1.7399 / 45.66 | asphere |
| 4 | 1.597125 | 0.67 | air | asphere |
| 5 | -3.43374 | 0.57 | 1.7399 / 45.66 | asphere |
| 6 | -0.96333 | 399.64 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.8536 | 8.827E-01 | -1.3483E+00 | -1.6544E+00 | 2.8235E+01 | -9.5399E+01 | 1.4856E+02 | -9.457E+01 |
| 2 | 28.006 | -3.7555E-02 | 7.5176E-01 | -1.2964E+01 | 8.2863E+01 | -2.6182E+02 | 3.8743E+02 | -2.2831E+02 |
| 3 | -15.916 | -5.4554E+00 | 3.3977E+01 | 4.7973E+01 | -9.924E+03 | 1.6934E+05 | -1.2527E+06 | 3.4662E+06 |
| 4 | 4.8551 | -1.4772E-01 | 5.9549E+00 | -1.4205E+01 | -9.881E+02 | 1.7467E+04 | -1.1348E+05 | 2.5827E+05 |
| 5 | -15.456 | -4.9533E-02 | 7.7808E-02 | -4.5691E-01 | 3.7734E+00 | -1.037E+01 | 1.4689E+01 | -8.0578E+00 |
| 6 | -0.28443 | -5.22E-03 | -1.7555E-01 | 1.3544E+00 | -5.7844E+00 | 1.3717E+01 | -1.6713E+01 | 8.6155E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4716 | mm | 0.018 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the drawings of the patent are for 925, 940 and 955 nm, but the table prints indices
  at the d line (1.6614, 1.7555, 2.0050). The printed focal lengths of the three lenses do not fit
  these. In all examples they give 1.6337 for 1.6614, 1.7399 for 1.7555. These calculated indices
  are used here. With them the printed focal length comes out, and the lens is sharp with the laser
  chip at the printed distance.
- The patent prints no numerical aperture and no stop. The picture height ("full-field image
  height") of 0.5 mm is taken as the half size of the laser chip.
- The table was read by an AI from the text of the patent and traced before it was taken.
