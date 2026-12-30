# Miniature camera lens, 6 elements, 1.02 mm, f/1.94

- lens: US11550131B2/example-1
- source: US11550131B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.02
- f_number: 1.94
- half_field_deg: 60.2
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd. from the patent "Imaging apparatus and
electronic device". It has 6 elements and twelve aspheric surfaces. The focal length is 1.02 mm at
f/1.94, with a half field of 60.2 degrees. It is the macro lens of a phone with three cameras. It is
made for objects 30 mm away.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 30 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.9181 | 0.1717 | 1.55 / 56.1 | element 1, asphere |
| 2 | 0.9828 | 0.4709 | air | asphere |
| 3 | 0.9552 | 0.1926 | 1.62 / 25.9 | element 2, asphere |
| 4 | 1.3329 | 0.2959 | air | asphere |
| 5 | infinity | 0.0348 | air | stop |
| 6 | 2.3896 | 0.3752 | 1.55 / 56.1 | element 3, asphere |
| 7 | -1.0077 | 0.2202 | air | asphere |
| 8 | -2.053 | 0.141 | 1.68 / 19.2 | element 4, asphere |
| 9 | 5.1618 | 0.0419 | air | asphere |
| 10 | 4.1621 | 0.5219 | 1.55 / 56.1 | element 5, asphere |
| 11 | -1.2053 | 0.213 | air | asphere |
| 12 | 0.5118 | 0.2234 | 1.64 / 24 | element 6, asphere |
| 13 | 0.4359 | 0.2481 | air | asphere |
| 14 | infinity | 0.066 | 1.52 / 64.2 | plate |
| 15 | infinity | 0.3474 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.6428E-02 | -5.991E-02 | 3.4612E-02 | -1.39E-02 | 3.816E-03 | -6.8E-04 | 7.04E-05 | -3.2E-06 |
| 2 | -0.3795 | 5.6381E-01 | -1.0786E+00 | -3.7964E-01 | 3.4466E+00 | -4.408E+00 | 1.7465E+00 | 0 | 0 |
| 3 | 0.2138 | -4.918E-02 | 6.9162E-01 | -4.42E+00 | 2.1239E+01 | -3.2053E+01 | 0 | 0 | 0 |
| 4 | 6.6372 | 2.8284E-01 | 3.4887E-01 | 4.6342E+00 | -7.9692E+00 | 5.1564E+01 | 0 | 0 | 0 |
| 6 | 9.3748 | -6.841E-02 | -2.7907E-01 | -4.479E-02 | -7.0481E+00 | 0 | 0 | 0 | 0 |
| 7 | 1.6145 | -2.071E-02 | 3.304E-03 | 4.75E-02 | -2.4034E-01 | 3.0599E-01 | 2.4885E-01 | -8.2666E-01 | 4.7055E-01 |
| 8 | 5.1264 | -7.117E-02 | -2.2354E-01 | 1.2634E+00 | -3.3628E+00 | 5.1862E+00 | -4.8404E+00 | 2.5271E+00 | -5.5642E-01 |
| 9 | 0 | -2.574E-02 | -3.4577E-01 | 1.1467E+00 | -1.9234E+00 | 1.962E+00 | -1.2139E+00 | 4.1831E-01 | -6.152E-02 |
| 10 | -71.1483 | 3.7059E-02 | -3.2172E-01 | 6.7775E-01 | -8.5848E-01 | 7.0967E-01 | -3.6305E-01 | 1.0344E-01 | -1.259E-02 |
| 11 | 0.309 | -1.9026E-01 | 4.7733E-01 | -7.993E-01 | 8.9298E-01 | -6.4741E-01 | 2.9131E-01 | -7.228E-02 | 7.435E-03 |
| 12 | -3.3479 | -1.0664E-01 | -5.5E-04 | 1.1218E-02 | 5.53E-04 | -3.09E-03 | 1.267E-03 | -2.1E-04 | 1.36E-05 |
| 13 | -2.3649 | -1.261E-01 | 5.9629E-02 | -1.955E-02 | 3.975E-03 | -4.4E-04 | 1.84E-05 | 8.93E-07 | -8.4E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.02 | mm | 0.011 | printed | table of Example 1 in text.md |
| ih | image height of the chief ray, magnitude | 60.2 deg | 1.83 | mm | 0.0366 | printed | table of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the table gives 1.011 mm and the patent prints 1.02. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding (1.517, 1.546,
  1.621, 1.642, 1.681), taken from the printed focal lengths of the single lenses, it is 1.022 mm.
- Real rays at 60 % of the aperture meet within 20 micrometers up to 70 % of the field, with these
  finer indices. Farther out they do not: steep edges with terms of high order cannot be followed
  with the printed digits, or a term is misprinted there.
- The table was read by an AI from the text of the patent and traced before it was taken.
