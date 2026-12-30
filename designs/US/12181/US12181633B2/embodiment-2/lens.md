# Wide-angle lens, 4 elements, 1.29 mm

- lens: US12181633B2/embodiment-2
- source: US12181633B2
- example: Embodiment 2, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.29
- f_number: not given
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 1.29 mm, with a half field
of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5906 behind surface 2, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 70.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.774 | 0.2989 | 1.54 / 55.9 | element 1, asphere |
| 2 | 4.2313 | 0.6106 | air | asphere |
| 3 | 6.5965 | 0.5787 | 1.55 / 56.1 | element 2, asphere |
| 4 | -1.3487 | 0.2792 | air | asphere |
| 5 | 4.429 | 0.6898 | 1.55 / 56.1 | element 3, asphere |
| 6 | -0.8826 | 0.02 | air | asphere |
| 7 | 1.6146 | 0.365 | 1.67 / 20.4 | element 4, asphere |
| 8 | 0.6008 | 0.3094 | air | asphere |
| 9 | infinity | 0.21 | 1.52 / 64.2 |  |
| 10 | infinity | 0.3508 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 8.284E-01 | -1.5298E+00 | 2.7696E+00 | -3.8137E+00 | 3.6627E+00 | -2.2441E+00 | 7.6803E-01 |
| 2 | 0 | 1.2102E+00 | -1.7547E+00 | 1.1971E+00 | 2.6924E+01 | -1.5996E+02 | 4.4465E+02 | -6.0333E+02 |
| 3 | 0 | -4.0935E-01 | 1.5143E+00 | -5.4431E+01 | 6.3812E+02 | -3.8408E+03 | 8.8339E+03 | 0 |
| 4 | -2.911 | -3.3675E-01 | -5.8485E+00 | 9.1612E+01 | -9.0234E+02 | 5.4405E+03 | -2.0537E+04 | 4.7185E+04 |
| 5 | -99 | 2.807E-01 | -1.4428E+00 | 6.5211E+00 | -2.2062E+01 | 4.5444E+01 | -5.4447E+01 | 3.1264E+01 |
| 6 | -1 | 8.185E-01 | -3.3818E+00 | 9.2438E+00 | -8.7175E+00 | -1.5138E+01 | 5.0453E+01 | -5.8298E+01 |
| 7 | 0 | -4.9718E-01 | -2.5831E+00 | 9.9428E+00 | -1.9799E+01 | 2.4918E+01 | -2.0479E+01 | 9.95E+00 |
| 8 | -1.5232 | -1.1927E+00 | 1.9818E+00 | -2.3967E+00 | 2.096E+00 | -1.2879E+00 | 5.3023E-01 | -1.3558E-01 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.1129E-01 | 0 |
| 2 | 3.1029E+02 | 0 |
| 3 | 0 | 0 |
| 4 | -6.0291E+04 | 3.2762E+04 |
| 5 | -2.4613E+00 | -3.1963E+00 |
| 6 | 3.2005E+01 | -6.9085E+00 |
| 7 | -2.107E+00 | 0 |
| 8 | 1.8707E-02 | -9.8E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.29 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.27834). The indexes
  are printed with two decimals only. The spaces add up to the printed TTL of 3.71 mm.
