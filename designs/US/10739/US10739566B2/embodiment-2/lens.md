# Miniature camera lens, 5 elements, 3.203 mm, f/1.94

- lens: US10739566B2/embodiment-2
- source: US10739566B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.203
- f_number: 1.94
- half_field_deg: 44.26
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.203 mm at f/1.94, with a half field
of 44.26 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.255 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.26 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.416 | 0.474 | 1.5445 / 55.99 | element 1, asphere |
| 2 | 3.851 | 0.319 | air | asphere |
| 3 | -6.473 | 0.385 | 1.8059 / 40.95 | element 2, asphere |
| 4 | -2.49 | 0.03 | air | asphere |
| 5 | -7.59 | 0.347 | 1.6713 / 19.24 | element 3, asphere |
| 6 | 5.94 | 0.387 | air | asphere |
| 7 | -2.711 | 0.843 | 1.615 / 25.92 | element 4, asphere |
| 8 | -0.993 | 0.175 | air | asphere |
| 9 | 5.845 | 0.475 | 1.6448 / 22.44 | element 5, asphere |
| 10 | 1.008 | 0.3 | air | asphere |
| 11 | infinity | 0.11 | 1.516 / 64.16 |  |
| 12 | infinity | 0.575 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.88889 | -5.9892E-02 | 2.9371E-01 | -2.1176E+00 | 8.8338E+00 | -2.3943E+01 | 4.0679E+01 | -4.2039E+01 |
| 2 | -2.4422 | 4.2105E-02 | -6.1209E-01 | 5.433E+00 | -3.0583E+01 | 1.0531E+02 | -2.2633E+02 | 2.9424E+02 |
| 3 | 4.6276 | -1.7976E-02 | -8.1042E-01 | 8.8202E+00 | -6.3644E+01 | 2.8572E+02 | -8.07E+02 | 1.3893E+03 |
| 4 | -4.7858 | -4.2E-01 | 1.9082E+00 | -9.3322E+00 | 3.1749E+01 | -7.2106E+01 | 9.7521E+01 | -6.3013E+01 |
| 5 | -16.033 | -6.4481E-01 | 2.5794E+00 | -1.1863E+01 | 4.0131E+01 | -9.4081E+01 | 1.3857E+02 | -1.1473E+02 |
| 6 | 21.984 | -2.1638E-01 | 3.7431E-01 | -9.1403E-01 | 1.9978E+00 | -3.3213E+00 | 3.7312E+00 | -2.5803E+00 |
| 7 | -5.4399 | -8.9617E-02 | -7.483E-02 | 1.9582E-02 | 3.4465E-01 | -5.3105E-01 | 3.2939E-01 | -4.989E-02 |
| 8 | -0.98846 | 1.0641E-01 | -2.1736E-01 | 3.1294E-01 | -3.2048E-01 | 2.1388E-01 | -6.2232E-02 | -4.4589E-03 |
| 9 | -90 | -3.003E-01 | 2.446E-01 | -1.1675E-01 | 3.7469E-02 | -8.4474E-03 | 1.3596E-03 | -1.5182E-04 |
| 10 | -6.2657 | -1.5283E-01 | 1.015E-01 | -4.8294E-02 | 1.5935E-02 | -3.6285E-03 | 5.5635E-04 | -5.4856E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 2.3975E+01 | -5.8222E+00 |
| 2 | -2.1114E+02 | 6.4125E+01 |
| 3 | -1.3312E+03 | 5.4466E+02 |
| 4 | 1.9197E+00 | 1.2769E+01 |
| 5 | 4.2083E+01 | -2.0141E+00 |
| 6 | 9.8205E-01 | -1.5711E-01 |
| 7 | -3.5592E-02 | 1.2089E-02 |
| 8 | 6.2151E-03 | -9.3865E-04 |
| 9 | 1.0565E-05 | -3.4156E-07 |
| 10 | 3.1551E-06 | -8.0753E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.202580008 | mm | 0.0128 | printed | lens table of Embodiment 2 in text.md |
| f_element3 | focal length of element 3 in air |  | -4.912654699 | mm | 0.0393 | printed | lens table of Embodiment 2 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.964328028 | mm | 0.0157 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- Aperture: the F-number is calculated from the printed entrance pupil diameter of 1.651 mm. Field:
  the text gives a full field of 88.52 degrees.
