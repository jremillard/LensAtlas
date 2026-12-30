# Projection lens, 7 elements, 65.533 mm

- lens: US5812326A/table-3
- source: US5812326A
- example: Table 3 in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 65.533
- magnification: -0.0625
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Wide angle lens". It has 7
elements and 7 aspheric surfaces. The focal length is 65.533 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 996.34 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image: the last surface. It is the picture panel, behind its cover glass.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 426.28 | 6.8 | 1.49018 / 57.8 | element 1, asphere |
| 2 | 37.148 | 46.62 | air | asphere |
| 3 | 82.424 | 10 | 1.58361 / 30.3 | element 2, asphere |
| 4 | 560.42 | 40.72 | air | asphere |
| 5 | -92.911 | 5 | 1.49018 / 57.8 | element 3, asphere |
| 6 | -72.361 | 2.31 | air | asphere |
| 7 | 333.82 | 16.25 | 1.67003 / 47.3 | element 4 |
| 8 | -51.453 | 0.2 | air |  |
| 9 | -74.227 | 4 | 1.84666 / 23.9 | element 5 |
| 10 | 333.5 | 4.84 | air |  |
| 11 | -204.72 | 12.17 | 1.62041 / 60.3 | element 6 |
| 12 | -59.623 | 105.28 | air |  |
| 13 | infinity | 2 | 1.49018 / 57.8 | element 7 |
| 14 | -72.522 | 10 | air | Fresnel surface, asphere |
| 15 | infinity | 3 | 1.51633 / 64.1 |  |
| 16 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.0268E-06 | -9.7357E-11 | 1.1114E-14 | 3.8507E-18 |
| 2 | 0 | -3.3032E-07 | -1.3809E-11 | -5.2379E-14 | -3.0522E-18 |
| 3 | 0 | -2.0984E-06 | -7.7541E-11 | -4.5846E-14 | 1.2895E-17 |
| 4 | 0 | -2.0827E-06 | 5.4503E-11 | -2.3577E-13 | -5.3937E-17 |
| 5 | 0 | 1.1568E-08 | -7.0208E-10 | -3.0943E-14 | -1.1018E-18 |
| 6 | 0 | 2.914E-06 | 6.8532E-10 | -9.1526E-15 | -5.4676E-19 |
| 14 | -6.3825 | -4.0057E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length of surfaces 1 to 4, e line |  | -389.92 | mm | 7 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is the second embodiment.
- Surface 14 is the Fresnel lens of the patent: light meets it at its vertex plane and is bent as if
  the surface had the slope of the curve at that height. The curve is given by the radius and the
  aspheric terms.
- The object is the screen. Its distance is calculated so that the image falls on the last surface,
  where the text has the picture panel.
- Focal lengths: the patent gives them for the e line (546.1 nm), although the indices are those of
  the d line. With the indices at the e line the first lens group has -389.89 mm (printed -389.92).
- The printed curvature of surface 14, -1.37889 x 10^-2, shows that its radius, printed as 72.522,
  has lost its minus sign.
- The magnification is -16.0 (screen to panel); the text says 16.
- Other setting: for the low magnification (10) the patent prints 39.41 and 107.3 behind surfaces 4
  and 12. That gives a magnification of 11.3 and a focal length of 66.5 mm instead of 66.87 mm, so
  107.3 is probably a misprint; about 108.15 would fit both. This setting was left out.
- The text prints a_10 of surfaces 5 and 6 as -0.11018 x 10^-7 and -0.54676 x 10^-8. The exponents
  have lost a 1: 10^-17 and 10^-18, as on the other surfaces. With 10^-7 the light would not reach
  the panel.
- The table was read by an AI from the text of the patent and traced before it was taken.
