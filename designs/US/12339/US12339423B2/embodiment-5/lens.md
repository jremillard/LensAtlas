# Small camera lens, 6 elements

- lens: US12339423B2/embodiment-5
- source: US12339423B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A small camera lens by Sekonix whose first lens has no power, so that its place matters little. It
has 6 plastic elements with aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.805 | 0.43 | 1.535 / 56 | element 1, asphere |
| 2 | 2.655 | 0.07 | air | asphere |
| 3 | 1.877 | 0.5 | 1.544 / 56 | element 2, asphere |
| 4 | -1.964 | 0.05 | air | asphere |
| 5 | -2.024 | 0.18 | 1.651 / 21.5 | element 3, asphere |
| 6 | infinity | 0.18 | air | asphere |
| 7 | 5.631 | 0.26 | 1.634 / 23.9 | element 4, asphere |
| 8 | 3.778 | 0.18 | air | asphere |
| 9 | -1.428 | 0.55 | 1.535 / 56 | element 5, asphere |
| 10 | -0.443 | 0.1 | air | asphere |
| 11 | infinity | 0.35 | 1.535 / 56 | element 6, asphere |
| 12 | 0.546 | 0.4 | air | asphere |
| 13 | infinity | 0.15 | 1.517 / 64.2 | filter |
| 14 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.13791 | -8.97852E-02 | -5.44549E-01 | 6.29622E+00 | -4.24032E+01 | 1.75291E+02 | -4.49951E+02 | 6.94988E+02 | -5.88365E+02 | 2.08928E+02 | 0 | 0 | 0 | 0 | 0 |
| 2 | 10.6902 | -7.77147E-01 | 1.58433E+00 | -1.6276E+01 | 1.37094E+02 | 6.9957E+02 | -2.18689E+03 | -4.08544E+03 | 4.17035E+03 | -1.77988E+03 | 0 | 0 | 0 | 0 | 0 |
| 3 | -7.14889 | -5.29444E-01 | 2.50747E-01 | -4.18398E+00 | 3.97365E+01 | -1.97003E+02 | 6.05713E+02 | -1.13043E+03 | 1.156E+03 | -4.88249E+02 | 0 | 0 | 0 | 0 | 0 |
| 4 | -4.61443 | 6.9438E-01 | -8.64627E+00 | -1.63785E+01 | 1.23177E+03 | -1.70586E+04 | 1.42115E+05 | -7.99558E+05 | 3.15E+06 | -8.78E+06 | 1.73E+07 | -2.35E+07 | 2.11E+07 | -1.12E+07 | 2.66E+06 |
| 5 | 0 | 1.67046E+00 | -1.13257E+01 | -6.20141E+01 | 2.19933E+03 | -2.66355E+04 | 2.03041E+05 | -1.07E+06 | 4.04E+06 | -1.1E+07 | 2.15E+07 | -2.94E+07 | 2.68E+07 | -1.47E+07 | 3.64E+06 |
| 6 | -71.6111 | 1.11244E+00 | -1.07713E+01 | 9.9574E+01 | -9.73518E+02 | 8.0586E+03 | -4.98991E+04 | 2.24067E+05 | -7.27646E+05 | 1.71E+06 | -2.85E+06 | 3.32E+06 | -2.55E+06 | 1.16E+06 | -2.37859E+05 |
| 7 | -89.3713 | -1.36991E-01 | -1.99844E+00 | 7.18447E+00 | -1.18625E+01 | 7.12186E+00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | -7.20193E-01 | 1.04034E+01 | -1.39912E+02 | 1.11799E+03 | -6.00067E+03 | 2.26501E+04 | -6.15318E+04 | 1.217E+05 | -1.75392E+05 | 1.82165E+05 | -1.3275E+05 | 6.43998E+04 | -1.86811E+04 | 2.45289E+03 |
| 9 | -97.9147 | -3.33964E+00 | 4.58318E+01 | -4.20032E+02 | 2.61981E+03 | -1.15121E+04 | 3.62311E+04 | -8.25646E+04 | 1.37107E+05 | -1.65711E+05 | 1.44016E+05 | -8.75294E+04 | 3.52482E+04 | -8.43362E+03 | 9.05953E+02 |
| 10 | -5.37959 | -2.2032E+00 | 2.05627E+01 | -1.3633E+02 | 6.22499E+02 | -2.00382E+03 | 4.63156E+03 | -7.77662E+03 | 9.54207E+03 | -8.5392E+03 | 5.50128E+03 | -2.47907E+03 | 7.39681E+02 | -1.30929E+02 | 1.03828E+01 |
| 11 | -80.012 | 1.73774E+00 | -9.19331E+00 | 2.94046E+01 | -6.66299E+01 | 1.10694E+02 | -1.37214E+02 | 1.2813E+02 | -9.03422E+01 | 4.77964E+01 | -1.86506E+01 | 5.19516E+00 | -9.74458E-01 | 1.09944E-01 | -5.62016E-03 |
| 12 | -6.72808 | 6.34116E-01 | -3.42153E+00 | 9.73701E+00 | -1.84012E+01 | 2.43569E+01 | -2.31873E+01 | 1.61075E+01 | -8.2108E+00 | 3.06145E+00 | -8.23568E-01 | 1.55335E-01 | -1.94589E-02 | 1.45209E-03 | -4.9E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_e2 | focal length of element 2 |  | 1.8416 | mm | 0.01 | printed | powers P2 to P6 in the text of embodiment 5 |
| f_e4 | focal length of element 4 |  | -18.8679 | mm | 0.214 | printed | powers P2 to P6 in the text of embodiment 5 |
| f_e5 | focal length of element 5 |  | 1 | mm | 0.01 | printed | powers P2 to P6 in the text of embodiment 5 |
| f_e6 | focal length of element 6 |  | -1.0173 | mm | 0.01 | printed | powers P2 to P6 in the text of embodiment 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length and no F-number. From the table the focal length is 2.711 mm.
- **Misprints:** four signs of table 10 are the other way round in all other embodiments and are
  turned here: surface 10, A6 (printed -20.56...) and A10 (printed -622...), surface 11, A4 (printed
  -1.738...), surface 8, A26 (printed -64399.8). With the printed signs the rays of the field do not
  meet at all.
- The table was read by an AI from the text of the patent and traced before it was taken.
