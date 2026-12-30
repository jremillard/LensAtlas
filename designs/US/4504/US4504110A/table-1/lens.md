# Infrared scanner with two mirrors and a tilting meniscus

- lens: US4504110A/table-1
- source: US4504110A
- example: Table 1, in text.md
- type: infrared lens
- elements: 8
- surfaces: sphere, even asphere, conic, mirror
- materials: catalog glass
- configurations: 1
- object: infinity
- wavelength_um: 10.0
- reading: AI

## Description

The optics of a heat seeker or thermal camera by Rockwell. A dome and two mirrors make a first
picture, three germanium lenses carry it on to the detector. In the converging light a thin meniscus
lens swings to and fro and moves the picture over the detector: a scanner without a turning mirror.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 45 mm
  for drawings.
- Field: not given in the text.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 88.9 | 5.08 | ZnS | dome |
| 2 | sphere | 83.82 | 62.992 | air |  |
| 3 | conic | -142.24 | -53.34 | mirror | primary mirror |
| 4 | even asphere | -204.2414 | 29.5402 | mirror | secondary mirror |
| 5 | sphere | -8.0264 | 2.032 | GERMANIUM | field lens |
| 6 | sphere | -9.2202 | 32.4866 | air |  |
| 7 | sphere | -326.5424 | 3.048 | GERMANIUM |  |
| 8 | sphere | -85.5472 | 1.016 | air |  |
| 9 | sphere | 27.051 | 3.048 | GERMANIUM |  |
| 10 | sphere | 31.369 | 6.35 | air |  |
| 11 | sphere | 212.09 | 2.54 | ZnSe | scanner, tilts |
| 12 | sphere | 203.2 | 3.81 | air |  |
| 13 | sphere | infinity | 1.016 | ZnS | window of the detector |
| 14 | sphere | infinity | 23.4442 | air |  |
| 15 | sphere | infinity |  |  | image |

At 10 um: ZnS 2.2005, germanium 4.0032, ZnSe 2.4065.

| surface | K | A4 |
|---|---|---|
| 3 | -0.7465 | 0 |
| 4 | 0 | 4.680521172066E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface |  | 23.4442 | mm | 0.5 | printed | Table 1, in text.md: d8 = 0.923 inches |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives lengths in inches. They were multiplied by 25.4 here.
- Radius of surface 2: the patent prints 3.500 inches for both sides of the dome. 3.300 inches is
  taken, a dome with one common center and 0.20 inches thick. With it the picture lies 0.919 inches
  behind the window (printed 0.923), with the printed number 0.671 inches.
- The table does not explain "ASPHERICITY": -0.7465 is taken as the conic constant of the primary
  mirror and 7.67E-3 (per cubic inch) as the r^4 term of the secondary mirror.
- The window of the detector is sapphire or zinc sulfide, says the text; zinc sulfide is taken here.
- The meniscus stands straight here. The text does not print its angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
