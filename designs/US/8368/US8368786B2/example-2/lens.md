# Miniature camera lens, 4 elements, 2.795 mm, f/2.88

- lens: US8368786B2/example-2
- source: US8368786B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.795
- f_number: 2.88
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens including at
least one lens block wherein a lens portion or lens portions are formed on a lens substrate, image
pickup device, digital apparatus and manufacturing method of image pickup lens". It has 4 elements
and 4 aspheric surfaces. The focal length is 2.795 mm at f/2.88, with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.764 | 0.339 | 1.51 / 57 | element 1, asphere |
| 2 | infinity | 0.3 | 1.52 / 64 | stop |
| 3 | infinity | 0.05 | 1.57 / 34 | element 2 |
| 4 | 2.066 | 0.354 | air | asphere |
| 5 | -2.349 | 0.063 | 1.51 / 57 | element 3, asphere |
| 6 | infinity | 1.038 | 1.52 / 64 |  |
| 7 | infinity | 0.419 | 1.57 / 34 | element 4 |
| 8 | 40.295 | 0.051 | air | asphere |
| 9 | infinity | 0.12 | air |  |
| 10 | infinity | 0.4 | 1.4714 / 65.2 |  |
| 11 | infinity | 0.046 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.65717 | 3.828E-03 | 3.7836E+00 | -2.7872E+01 | 9.0731E+01 | 5.7728E+00 | -4.4566E+02 | -8.5072E+02 |
| 4 | 6.193 | 3.2777E-01 | -2.2506E+00 | 2.7026E+01 | -1.2223E+02 | 3.6361E+02 | -3.4153E+02 | 3.6496E+01 |
| 5 | -6.2923 | -6.1202E-01 | -4.9616E-01 | -4.3802E+00 | 8.6579E+01 | -6.0356E+02 | 1.5297E+03 | -1.3401E+03 |
| 8 | 9.0315 | -6.9099E-02 | 2.1782E-01 | -5.2328E-01 | 5.6027E-01 | -3.3684E-01 | 1.16E-01 | -2.1794E-02 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 6.4474E+03 | -8.0163E+03 |
| 4 | -1.5282E+00 | -2.1354E+02 |
| 5 | 8.1939E+01 | -1.7211E+02 |
| 8 | 1.9364E-03 | -5.5582E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.795 | mm | 0.0112 | printed | lens table of Example 2 in text.md |
| ih | image height of the chief ray, magnitude | 31.001 deg | 1.75 | mm | 0.035 | printed | lens table of Example 2 in text.md |
| bf | paraxial image distance from the last surface |  | 0.046 | mm | 0.006 | printed | last thickness of table 2 in text.md |
| f_b1 | focal length of surfaces 1 to 4 |  | 2.105 | mm | 0.00842 | printed | table 2 in text.md |
| f_b2 | focal length of surfaces 5 to 8 |  | -4.267 | mm | 0.0171 | printed | table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- As printed, the lens is not sharp: 0.011 mm on the axis, 0.1 mm at the edge of the field. Several
  single changes of the aspheric terms of surfaces 4 and 5 would help, none of them for the whole
  field, so nothing is changed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
