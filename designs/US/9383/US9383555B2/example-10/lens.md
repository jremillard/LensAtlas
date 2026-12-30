# Camera lens, 6 elements, 4.63 mm

- lens: US9383555B2/example-10
- source: US9383555B2
- example: Example 10, in text.md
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

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.1016 | 1.00005 | 1.5891 / 61.1 | element 1 |
| 2 | 3.1717 | 1.59333 | air |  |
| 3 | 8.6687 | 3.7 | 1.883 / 40.8 | element 2 |
| 4 | -5.4486 | 0.00002 | air |  |
| 5 | infinity | 0.70002 | air | stop |
| 6 | -5.2309 | 0.7 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 7.1135 | 0.15 | air | asphere |
| 8 | 4.0188 | 2.30004 | 1.5339 / 56 | element 4, asphere |
| 9 | -4.2339 | 0.2 | air |  |
| 10 | -50 | 1.80007 | 1.5339 / 56 | element 5, asphere |
| 11 | -12.0189 | 0.6 | air | asphere |
| 12 | -12.0608 | 0.70002 | 1.6336 / 23.6 | element 6, asphere |
| 13 | infinity | 3 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.09153 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 3.6772145E-03 | -1.7394321E-03 | 5.0613802E-04 | -7.7842783E-04 | -1.3937288E-04 | 5.5792526E-05 | 7.2375511E-06 | 7.2180784E-06 |
| 7 | -1 | 1.8826424E-03 | -1.6529237E-03 | -3.0513283E-03 | 6.4270281E-04 | 2.5283385E-04 | -1.6759346E-04 | 7.7273291E-05 | -1.4400348E-05 |
| 8 | -4.1504 | 1.7270468E-03 | -6.0662635E-03 | 6.3232117E-04 | -1.6781281E-04 | -3.5356384E-05 | 5.2235885E-05 | 1.3186518E-05 | -1.0937991E-05 |
| 10 | -1 | 1.6111077E-03 | 3.7710753E-03 | 1.1186519E-04 | -2.3094975E-04 | -7.6821948E-05 | 3.9274522E-05 | 0 | 0 |
| 11 | -1 | -3.2264468E-03 | 8.8080607E-03 | 1.1771203E-03 | -2.1788291E-03 | -9.1906575E-04 | 3.6106312E-04 | 0 | 0 |
| 12 | -1 | -1.6340241E-02 | 1.5962307E-02 | -5.5481006E-03 | -1.6271278E-03 | -2.0117402E-04 | 1.6266229E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
