# Mirror lens for extreme ultraviolet lithography, 6 mirrors, NA 0.3

- lens: US7714307B2/table-20
- source: US7714307B2
- example: Tables 18 to 21, Fig. 36, in text.md
- type: lithography, mirrors
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.3
- wavelength_um: 0.0135
- reading: AI

## Description

A ring field projection system of 6 aspheric mirrors for 13.5 nm by ASML, from the patent "Method of
designing a projection system, lithographic apparatus and device manufacturing method". It pictures
a mask four times smaller on a wafer, one narrow ring at a time.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 13.5 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 599 from surface 1.
- Stop: surface 2.
- Aperture: numerical aperture 0.3. It is printed for the side of the image.
- Field: image heights up to 29.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -11649.62807 | -420.38 | mirror |  |
| 2 | even asphere | 756.22 | 450.22 | mirror | aperture stop |
| 3 | even asphere | 382.51 | -397.23 | mirror |  |
| 4 | even asphere | 358.48 | 786.6 | mirror |  |
| 5 | even asphere | 368.18 | -328.61 | mirror |  |
| 6 | even asphere | 401.58 | 346.62 | mirror |  |
| 7 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | 1.27808E-09 | -7.70834E-15 | 1.08806E-19 | 1.44611E-24 | -1.32003E-28 |
| 2 | -1 | 1.28858E-10 | -3.0439E-15 | -1.03997E-19 | 7.79798E-25 | 0 |
| 3 | -1 | 4.99689E-09 | -7.16941E-14 | 2.40645E-17 | -2.97337E-21 | 1.48591E-25 |
| 4 | -1 | -2.8319E-08 | 6.48095E-13 | -6.87654E-18 | 2.16269E-23 | 8.53426E-29 |
| 5 | -1 | 1.56374E-08 | 4.00468E-13 | -1.32774E-18 | 3.49147E-22 | -2.6191E-25 |
| 6 | -1 | 2.13882E-09 | 7.73607E-15 | 3.27542E-20 | 3.54263E-25 | -1.24655E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | 0.25 |  | 0.0008 | printed | Table 18 |
| bf | paraxial image distance from the last mirror |  | 346.62 | mm | 0.03 | printed | Table 20 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is a narrow ring from 28.5 to 29.5 mm on the wafer. On the axis the mirrors stand in
  each other's way; the light is traced there only to check the table.
- **Doubtful values:** traced in space, a point of the ring is blurred over 0.008 mm, while the
  patent prints an rms of 0.03 waves. So one printed number is slightly wrong. A coefficient a of
  mirror 4 of -2.8333E-08 in place of the printed -2.83190E-08 would make it sharp, but this is no
  simple misprint, and the printed number is kept. Magnification and image distance follow. `bf` is
  printed 346.62, calculated 346.37 for rays near the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 0.3 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification 0.25), and the patent gives the
  numerical aperture where the picture is.
