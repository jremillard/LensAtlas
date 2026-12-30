# Laser scanning lens, 2 elements

- lens: US6417509B1/scanning-lens
- source: US6417509B1
- example: Data of the scanning image forming optical system, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 39.12
- wavelength_um: 0.655
- reading: AI

## Description

An f-theta lens for a laser printer, by Ricoh, made of two lenses. Toric surfaces give it a
different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- The patent does not print the wavelength of the index. The indices are those at 655 nm, the
  wavelength of the related patent US6509995B1.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The curvature across the scan line changes along it: 1/r(Y) = 1/r + B1 Y + B2 Y² + B3 Y³ + …, with
  Y along the scan line and r the radius in the radius cell. It is measured in the plane parallel to
  the axis.
- The terms of the 4th and 6th order across the scan line: C is the conic constant KS across the
  scan line, I and K are the coefficients of x⁴ and x⁶, each a sum over the powers of Y.

## System

- Object at infinity.
- Stop: 47.976 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 39.12 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -242.186, x: -242.337 | 31.572 | 1.52716 | asphere |
| 2 | toroid | y: -83.064, x: 138.908 | 81.808 | air | asphere |
| 3 | toroid | y: -239.054, x: -78.986 | 9.854 | 1.52716 | asphere |
| 4 | toroid | y: -218.79, x: -26.516 | 145 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.693347 | -3.70017E-09 | 5.39622E-12 | -2.68766E-14 | 3.28917E-18 | 0 | 0 | 0 |
| 2 | -0.237022 | 5.27513E-08 | -2.06725E-13 | 6.19164E-16 | -2.12715E-18 | 0 | 0 | 0 |
| 3 | -9.08134 | -1.36973E-10 | -1.03614E-12 | -1.50199E-16 | -1.26692E-21 | -4.03007E-25 | 5.73396E-30 | 1.68846E-33 |
| 4 | -7.44526 | -7.05574E-08 | 1.94608E-13 | -1.36055E-16 | -5.23122E-21 | -1.53498E-25 | -2.05165E-29 | -2.41955E-34 |

Change of the curvature across the scan line:

| surface | B1 | B2 | B3 | B4 | B5 | B6 | B7 | B8 | B9 | B10 | B11 | B12 | B13 | B14 | B15 | B16 | B17 | B18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.085E-05 | 0 | 4.46227E-09 | 0 | -1.498E-12 | 0 | -1.19546E-15 | 0 | 1.43182E-18 | 0 | -3.52249E-22 | 0 | -2.80724E-25 | 0 | 1.30393E-28 | 0 | 0 |
| 2 | 1.12848E-05 | 0 | 8.24141E-09 | 0 | -8.37007E-12 | 0 | 1.60925E-15 | 0 | 1.03355E-19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 1.54737E-06 | 0 | 2.80104E-10 | 0 | -1.24917E-13 | 0 | 2.52195E-17 | 0 | -3.61122E-21 | 0 | 2.91349E-25 | 0 | -1.64519E-29 | 0 | 1.7857E-33 | 0 | -1.07473E-37 | 0 |
| 4 | 0 | -1.1619E-08 | 0 | -2.26696E-11 | 0 | -1.57396E-15 | 0 | 4.5789E-20 | 0 | -3.84376E-24 | 0 | -7.46478E-28 | 0 | -5.87572E-32 | 0 | 1.10235E-36 | 0 | 1.59801E-40 |

Conic constant of surface 4 across the scan line:

| surface | C0 |
|---|---|
| 4 | -3.14917E-01 |

Higher terms of surface 4 across the scan line:

| term | surface 4 |
|---|---|
| x^4 y^0 | 3.16572E-06 |
| x^4 y^1 | -1.36982E-09 |
| x^4 y^2 | 1.20856E-10 |
| x^4 y^3 | 4.13789E-12 |
| x^4 y^4 | 3.06818E-13 |
| x^4 y^5 | -7.26971E-15 |
| x^4 y^6 | -1.19343E-16 |
| x^4 y^7 | 4.38963E-18 |
| x^4 y^8 | 1.31447E-20 |
| x^4 y^9 | -1.20277E-21 |
| x^4 y^10 | -2.13776E-24 |
| x^4 y^11 | 1.71321E-25 |
| x^4 y^12 | 7.8714E-28 |
| x^4 y^13 | -1.31268E-29 |
| x^4 y^14 | -1.24114E-31 |
| x^4 y^15 | 5.10054E-34 |
| x^4 y^16 | 8.22184E-36 |
| x^4 y^17 | -7.80479E-39 |
| x^4 y^18 | -1.96998E-40 |
| x^6 y^0 | 3.36579E-08 |
| x^6 y^1 | 5.70681E-11 |
| x^6 y^2 | -1.18665E-11 |
| x^6 y^3 | -1.65174E-13 |
| x^6 y^4 | -6.31836E-15 |
| x^6 y^5 | 3.09419E-16 |
| x^6 y^6 | -1.455E-18 |
| x^6 y^7 | -1.96601E-19 |
| x^6 y^8 | 3.00451E-21 |
| x^6 y^9 | 5.6936E-23 |
| x^6 y^10 | -9.50625E-25 |
| x^6 y^11 | -8.67173E-27 |
| x^6 y^12 | 1.36241E-28 |
| x^6 y^13 | 7.22104E-31 |
| x^6 y^14 | -1.01551E-32 |
| x^6 y^15 | -3.11569E-35 |
| x^6 y^16 | 3.82264E-37 |
| x^6 y^17 | 5.45418E-40 |
| x^6 y^18 | -5.72169E-42 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image along the scan line (y) from the last surface, on the drum |  | 145 | mm | 0.6 | printed | Data of the scanning image forming optical system, in text.md |
| tilt | paraxial image of the turning mirror across the scan line (x), distance from the last surface: it lies on the drum |  | 145 | mm | 0.5 | printed | Data of the scanning image forming optical system, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The same scanning lens is in US6509995B1, US6606179B2 and US6801351B2, there with fewer digits.
  They print 72.560 mm from the turning mirror to surface 1. With 47.976 mm, the distance printed
  here, the mirror is imaged exactly onto the drum.
- B8 of surface 4 is printed 4.57890E-20 here and -4.5789E-20 in the related patents.
- Two powers of ten are printed without their minus sign: 1.59801E40 (B18) and -1.96998E40 (i18) of
  surface 4; the related patents have E-40.
- a00 of surface 4, -7.44526, is the conic constant K.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -0.725:
  the image lies 145.0 mm behind the lens, the drum 145.0 mm.
- Check over the whole scan up to 39.12 degrees on both sides: along the scan line the focus stays
  within 0.5 mm of the drum. Across it the focus lies between -0.9 and +4.4 mm from the drum if the
  line focus stands exactly on the turning point of the light, and the magnification from the mirror
  to the drum is between 0.71 and 0.73.
- The table was read by an AI from the text of the patent and traced before it was taken.
