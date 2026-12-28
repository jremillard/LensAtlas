# Miniature camera lens, 6 elements, 2.9 mm, f/2.25

- lens: US12000980B2/embodiment-4
- source: US12000980B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.9
- f_number: 2.25
- half_field_deg: 43.97
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 2.9 mm at f/2.25, with a half field
of 43.97 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.97 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.007 | 0.393 | 1.544 / 56.08 | 1 in the patent, element 1, asphere |
| 3 | 3.417 | 0.04 | air | 2 in the patent, asphere |
| 4 | 14.871 | 0.191 | 1.6913 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 4.1 | 0.152 | air | 4 in the patent, asphere |
| 6 | 24.178 | 0.222 | 1.6173 / 26.22 | 5 in the patent, element 3, asphere |
| 7 | -22.722 | 0.219 | air | 6 in the patent, asphere |
| 8 | 214.806 | 0.217 | 1.6497 / 21.45 | 7 in the patent, element 4, asphere |
| 9 | 6.119 | 0.327 | air | 8 in the patent, asphere |
| 10 | 3.024 | 0.454 | 1.544 / 56.06 | 9 in the patent, element 5, asphere |
| 11 | -4.802 | 0.429 | air | 10 in the patent, asphere |
| 12 | -1.591 | 0.268 | 1.5352 / 56.11 | 11 in the patent, element 6, asphere |
| 13 | 13.714 | 0.1 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.258 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1778 | 1.3212E-01 | 1.8036E-01 | -1.6581E+00 | 1.1346E+01 | -5.3278E+01 | 1.5497E+02 | -2.7572E+02 |
| 3 | 4.5589 | -2.415E-01 | -1.0374E-01 | -9.7797E-01 | 1.9499E+01 | -1.1991E+02 | 3.8019E+02 | -6.3735E+02 |
| 4 | 369.39 | -1.2887E-01 | 3.3354E-01 | -3.1885E-01 | 1.4004E+01 | -1.0052E+02 | 3.4709E+02 | -6.0561E+02 |
| 5 | -46.702 | 1.7678E-01 | 9.1056E-01 | -8.216E+00 | 9.4207E+01 | -6.4471E+02 | 2.7039E+03 | -6.7861E+03 |
| 6 | 1500 | -2.4956E-01 | 9.937E-01 | -1.3284E+01 | 1.1104E+02 | -6.5801E+02 | 2.5696E+03 | -6.2386E+03 |
| 7 | -643.42 | -3.0306E-01 | 6.2001E-01 | -1.9586E-01 | -4.0349E+01 | 3.3192E+02 | -1.3773E+03 | 3.2435E+03 |
| 8 | 81368 | -7.9914E-01 | 2.5968E+00 | -9.1087E+00 | 6.8869E+00 | 7.9361E+01 | -3.8776E+02 | 8.315E+02 |
| 9 | -493.25 | -6.0602E-01 | 1.829E+00 | -5.6929E+00 | 1.2635E+01 | -1.9059E+01 | 1.8761E+01 | -1.1232E+01 |
| 10 | -23.323 | -4.5938E-01 | 9.5109E-01 | -1.7423E+00 | 2.3323E+00 | -2.2277E+00 | 1.3775E+00 | -5.0582E-01 |
| 11 | 5.7181 | -4.3222E-01 | 7.703E-01 | -1.0792E+00 | 1.3781E+00 | -1.3266E+00 | 8.1231E-01 | -2.9247E-01 |
| 12 | -1.6487 | -6.2553E-01 | 1.0292E+00 | -8.8011E-01 | 4.8537E-01 | -1.7774E-01 | 4.281E-02 | -6.5173E-03 |
| 13 | -28.128 | -1.1771E-01 | 1.0627E-01 | -7.8289E-02 | 4.1497E-02 | -1.7211E-02 | 5.316E-03 | -1.0955E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.5514E+02 | -9.095E+01 |
| 3 | 5.1539E+02 | -1.5725E+02 |
| 4 | 5.2803E+02 | -2.0626E+02 |
| 5 | 9.4134E+03 | -5.452E+03 |
| 6 | 8.396E+03 | -4.6265E+03 |
| 7 | -4.1392E+03 | 2.249E+03 |
| 8 | -9.0324E+02 | 3.9894E+02 |
| 9 | 3.6421E+00 | -4.8555E-01 |
| 10 | 9.9519E-02 | -8.0685E-03 |
| 11 | 5.6392E-02 | -4.4878E-03 |
| 12 | 5.6917E-04 | -2.1766E-05 |
| 13 | 1.2923E-04 | -6.4455E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.97 deg | 2.92 | mm | 0.0584 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 3.05706): model chief ray fails above about 42 deg; 2.57 at 40
  deg is consistent with 2.92.
