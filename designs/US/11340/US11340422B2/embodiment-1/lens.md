# Miniature camera lens, 6 elements, 3.245 mm, f/2

- lens: US11340422B2/embodiment-1
- source: US11340422B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.245
- f_number: 2
- half_field_deg: 44.88
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.245 mm at f/2, with a half field of
44.88 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.88 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.996 | 0.22 | 1.5445 / 55.99 | element 1, asphere |
| 2 | 2.264 | 0.035 | air | asphere |
| 3 | 2.348 | 0.424 | 1.5445 / 55.99 | element 2, asphere |
| 4 | 10.024 | 0.171 | air | asphere |
| 5 | 3.068 | 0.23 | 1.6613 / 20.37 | element 3, asphere |
| 6 | 3.084 | 0.324 | air | asphere |
| 7 | -4.892 | 0.431 | 1.5352 / 56.09 | element 4, asphere |
| 8 | -1.993 | 0.196 | air | asphere |
| 9 | -0.764 | 0.295 | 1.6713 / 19.24 | element 5, asphere |
| 10 | -1.21 | 0.039 | air | asphere |
| 11 | 1.041 | 0.883 | 1.5352 / 56.09 | element 6, asphere |
| 12 | 1.104 | 0.942 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.68938 | -6.4617E-02 | -4.7449E-03 | -8.173E-02 | 3.7558E-02 | 1.1412E-02 | -2.2566E-02 | 9.4587E-04 |
| 2 | 1.5976 | -7.5025E-03 | 2.1031E-02 | -2.388E-01 | -7.5386E-02 | 2.383E-01 | 2.0068E-01 | -3.5109E-01 |
| 3 | 1.2719 | 4.0942E-02 | 6.7309E-02 | -2.3355E-01 | -1.1706E-01 | 1.8333E-01 | 2.6331E-01 | -4.1713E-01 |
| 4 | 0 | -1.0692E-01 | 4.8243E-02 | -1.5815E-01 | 2.5027E-02 | 5.9227E-02 | -9.9217E-02 | 4.5603E-02 |
| 5 | -5.142 | -1.1388E-01 | -4.4578E-02 | -8.8465E-02 | -1.664E-02 | 8.6879E-02 | 1.0359E-01 | -4.6544E-02 |
| 6 | 3.3408 | -4.8269E-02 | -8.3266E-02 | -7.8549E-03 | 4.378E-02 | 5.4034E-03 | -1.1815E-02 | 2.4651E-03 |
| 7 | 0 | -1.2264E-01 | 3.3361E-02 | 2.178E-02 | -2.2188E-02 | -3.6283E-03 | 8.2201E-02 | -7.3116E-02 |
| 8 | 1.4353 | -1.2991E-01 | 4.7488E-02 | 2.3949E-02 | 8.0813E-03 | 9.8211E-03 | 4.9886E-03 | 1.1976E-04 |
| 9 | -5.8074 | -2.8277E-02 | -4.4119E-03 | 5.8893E-03 | 3.1685E-04 | -3.8124E-03 | -1.7303E-03 | -8.2154E-05 |
| 10 | -5.2347 | 3.8957E-02 | -1.8125E-02 | -1.0484E-03 | 3.927E-04 | 1.9968E-04 | 5.3293E-05 | -3.1648E-05 |
| 11 | -7.1725 | -7.3572E-02 | 1.1164E-02 | 1.1823E-04 | -4.734E-05 | -5.3865E-06 | -2.0513E-06 | 3.3368E-07 |
| 12 | -4.4804 | -3.8876E-02 | 6.7548E-03 | -9.4096E-04 | 5.4282E-05 | -4.716E-07 | -7.8589E-08 | 6.4904E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.245 | mm | 0.013 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
