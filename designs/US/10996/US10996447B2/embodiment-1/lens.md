# Dot projector lens, 3 lenses, 4.5914 mm

- lens: US10996447B2/embodiment-1
- source: US10996447B2
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.5914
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

- Object at a distance of 0.3 from surface 1.
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.8 for drawings.
- Field: object heights up to 0.5.
- Image: the lit scene, at the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.771302 | 0.52 | 1.6337 / 20.41 | asphere |
| 2 | 3.307817 | 0.681 | air | asphere |
| 3 | -0.82704 | 0.18 | 1.7399 / 45.66 | asphere |
| 4 | 1.107733 | 0.765 | air | asphere |
| 5 | -2.66174 | 0.554 | 1.7399 / 45.66 | asphere |
| 6 | -0.91684 | 399.64 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.5719 | 8.136E-01 | -3.4019E-01 | -7.3706E+00 | 5.4145E+01 | -1.7752E+02 | 2.9173E+02 | -2.0123E+02 |
| 2 | 20.134 | -4.2185E-01 | 3.8325E+00 | -2.9554E+01 | 1.2998E+02 | -3.395E+02 | 4.5261E+02 | -2.4287E+02 |
| 3 | -21.521 | -6.1162E+00 | 6.4612E+01 | -9.7128E+02 | 1.1669E+04 | -9.5547E+04 | 4.0829E+05 | -5.7878E+05 |
| 4 | 2.0396 | 6.9299E-02 | 1.2612E+01 | -2.9316E+02 | 5.4924E+03 | -5.9735E+04 | 3.3542E+05 | -7.5371E+05 |
| 5 | -8.596 | -7.2655E-02 | 3.4101E-02 | -5.4827E-02 | 1.4854E+00 | -5.8489E+00 | 1.0452E+01 | -6.283E+00 |
| 6 | -0.28242 | -1.0843E-02 | -1.324E-01 | 1.03E+00 | -4.6655E+00 | 1.1432E+01 | -1.4442E+01 | 7.5454E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5914 | mm | 0.018 | printed | Table 1 |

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
