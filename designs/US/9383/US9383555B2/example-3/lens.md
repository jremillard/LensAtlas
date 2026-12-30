# Camera lens, 6 elements, 4.63 mm

- lens: US9383555B2/example-3
- source: US9383555B2
- example: Example 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.63
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 4.63 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.0107 | 1.00005 | 1.5891 / 61.1 | element 1 |
| 2 | 3.0422 | 1.68716 | air |  |
| 3 | 7.9319 | 3.00019 | 1.883 / 40.8 | element 2 |
| 4 | -5.4959 | 0.00002 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | -3.6033 | 0.7 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 13.3327 | 0.15 | air | asphere |
| 8 | 3.8015 | 2.30004 | 1.5339 / 56 | element 4, asphere |
| 9 | -4.3179 | 0.2 | air |  |
| 10 | -10000 | 1.80007 | 1.5339 / 56 | element 5, asphere |
| 11 | -11.8194 | 0.50036 | air | asphere |
| 12 | -9.2974 | 0.70002 | 1.6336 / 23.6 | element 6, asphere |
| 13 | infinity | 2.6 | air |  |
| 14 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.35643 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 7.7486443E-03 | 1.2716555E-03 | -4.333643E-04 | -2.1760088E-04 | -2.5513301E-05 | -7.5523981E-06 | -2.2859767E-05 | 1.6889624E-05 |
| 7 | -1 | 2.6789274E-03 | -1.0103058E-03 | -5.7293572E-04 | 1.9851144E-04 | -1.4341074E-04 | -1.6766734E-06 | 7.7273291E-05 | -1.4400348E-05 |
| 8 | -4.1504 | -6.2026828E-03 | 2.7236052E-03 | -3.0511802E-04 | -1.717942E-04 | -3.0608921E-05 | 1.8431415E-05 | -2.0068488E-06 | 1.4573847E-07 |
| 10 | -1 | -1.1390821E-03 | -1.1756415E-03 | -9.1406236E-04 | -4.886507E-04 | -4.9534555E-05 | 1.5848561E-04 | 0 | 0 |
| 11 | -1 | -1.7517292E-03 | 1.399276E-04 | 4.5056149E-04 | -1.3115059E-03 | -5.2267657E-04 | 3.9550621E-04 | 0 | 0 |
| 12 | -1 | -2.285883E-03 | 1.3920545E-03 | -1.9586408E-03 | -7.2439547E-04 | -1.49112E-05 | 1.5513427E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
