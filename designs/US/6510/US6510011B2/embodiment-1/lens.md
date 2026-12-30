# Disc objective of two half balls, NA 0.85, 400 nm

- lens: US6510011B2/embodiment-1
- source: US6510011B2
- example: Specific embodiment of FIG. 3, in text.md
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- numerical_aperture: 0.85
- wavelength_um: 0.4
- reading: AI

## Description

A strong objective for optical discs with blue light, by Philips. Both lenses are half balls of
glass. A thin layer of lacquer on each round side gives it its aspheric shape. The flat sides make
the lenses easy to hold and to line up.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 400 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 3.0.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.019 | 1.595 | lacquer layer on element 1, asphere |
| 2 | 2.07 | 2.3 | 1.499 | element 1, FK5 |
| 3 | infinity | 0.356 | air |  |
| 4 | infinity | 0.007 | 1.595 | lacquer layer on element 2, asphere |
| 5 | 0.85 | 0.97 | 1.499 | element 2, FK5 |
| 6 | infinity | 0.15 | air |  |
| 7 | infinity | 0.1 | 1.624 | cover layer of the disc |
| 8 | infinity | 0 | air |  |

Materials are given by their refractive index.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.643886E-01 | 8.869125E-03 | -3.3763645E-06 | 1.4305415E-03 | -1.3369808E-03 | 6.112074E-04 | -1.4547052E-04 | 1.2928731E-05 |
| 4 | 0 | 6.052026E-01 | 2.1991899E-01 | 1.2419616E-01 | 2.3176954E-02 | 1.5057964E-01 | 5.6573255E-01 | -1.2308544E+00 | 7.3899785E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| numerical_aperture | numerical aperture at the image | sine of the edge ray for a beam 3.0 mm wide, on the axis | 0.85 |  | 0.005 | printed | Embodiment of FIG. 3, text.md |
| image_distance | distance of the focus behind the cover layer | on the axis, best focus | 0 | mm | 0.002 | printed | Embodiment of FIG. 3, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives 2.319 mm and 0.977 mm as thicknesses on the axis. They include the lacquer layers
  of 0.019 and 0.007 mm: with 2.3 mm and 0.97 mm of glass the light comes together to 0.006 waves
  exactly behind the cover layer, otherwise 0.4 waves are left.
- The refractive index of the glass FK5 is given as 1.499 at 400 nm, that of the lacquer as 1.595.
  No Abbe number of the lacquer is given.
- The table was read by an AI from the text of the patent and traced before it was taken.
