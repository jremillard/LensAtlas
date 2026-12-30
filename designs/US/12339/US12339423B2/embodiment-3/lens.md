# Small camera lens, 6 elements

- lens: US12339423B2/embodiment-3
- source: US12339423B2
- example: Embodiment 3, in text.md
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
| 1 | 2.864 | 0.32 | 1.535 / 56 | element 1, asphere |
| 2 | 2.752 | 0.14 | air | asphere |
| 3 | 1.655 | 0.5 | 1.544 / 56 | element 2, asphere |
| 4 | -2.999 | 0.12 | air | asphere |
| 5 | -2.429 | 0.15 | 1.651 / 21.5 | element 3, asphere |
| 6 | infinity | 0.22 | air | asphere |
| 7 | 18.931 | 0.21 | 1.634 / 23.9 | element 4, asphere |
| 8 | 7.364 | 0.18 | air | asphere |
| 9 | -1.646 | 0.55 | 1.535 / 56 | element 5, asphere |
| 10 | -0.452 | 0.1 | air | asphere |
| 11 | infinity | 0.26 | 1.535 / 56 | element 6, asphere |
| 12 | 0.57 | 0.41 | air | asphere |
| 13 | infinity | 0.15 | 1.517 / 64.2 | filter |
| 14 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -5.61069 | -1.22754E-01 | -5.44561E-01 | 5.34271E+00 | -3.30535E+01 | 1.27493E+02 | -3.09309E+02 | 4.59238E+02 | -3.79869E+02 | 1.33822E+02 | 0 | 0 | 0 | 0 | 0 |
| 2 | 10.402 | -5.577E-01 | 7.5502E-01 | -8.06525E+00 | 5.5349E+01 | -2.2975E+02 | -6.03626E+02 | -9.78456E+02 | 8.9117E+02 | -3.48935E+02 | 0 | 0 | 0 | 0 | 0 |
| 3 | -1.90379 | -2.1904E-01 | -6.48229E-01 | 5.46441E+00 | -3.55705E+01 | 1.4922E+02 | -3.79866E+02 | 5.80474E+02 | -4.91911E+02 | 1.77758E+02 | 0 | 0 | 0 | 0 | 0 |
| 4 | -4.61443 | 7.28761E-02 | -6.99222E-01 | 2.17183E+00 | -5.94552E+00 | 9.79514E+00 | 4.52218E-01 | -2.38318E+01 | -2.51652E+01 | 2.62964E+02 | -5.93493E+02 | 7.01425E+02 | -4.7731E+02 | 1.7761E+02 | -2.8119E+01 |
| 5 | 0 | 1.01747E+00 | -2.95105E+00 | -1.23975E+02 | 2.44982E+03 | -2.65522E+04 | 1.94559E+05 | -1.01E+06 | 3.84E+06 | -1.06E+07 | 2.09E+07 | -2.91E+07 | 2.69E+07 | -1.48E+07 | 3.69E+06 |
| 6 | -71.6111 | 1.06339E+00 | -6.18103E+00 | -7.40443E-01 | 3.31156E+02 | -3.42273E+03 | 2.09668E+04 | -8.84345E+04 | 2.6732E+05 | -5.84978E+05 | 9.1989E+05 | -1.01E+06 | 7.42499E+05 | -3.24753E+05 | 6.41439E+04 |
| 7 | -89.3713 | -1.19319E-02 | -1.88339E+00 | 5.34053E+00 | -8.76871E+00 | 5.51934E+00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | -4.16607E-01 | 7.82849E-01 | 2.47621E+00 | -1.38451E+02 | 1.39631E+03 | -7.90203E+03 | 2.93882E+04 | -7.55962E+04 | 1.36604E+05 | -1.7264E+05 | 1.49114E+05 | -8.3716E+04 | 2.74856E+04 | -3.99926E+03 |
| 9 | -97.9147 | -3.02787E+00 | 3.14121E+01 | -2.7041E+02 | 1.72585E+03 | -8.08852E+03 | 2.7715E+04 | -6.92593E+04 | 1.2594E+05 | -1.65555E+05 | 1.55019E+05 | -1.00473E+05 | 4.27238E+04 | -1.07E+04 | 1.1943E+03 |
| 10 | -4.84044 | -1.8849E+00 | 1.58226E+01 | -1.04154E+02 | 4.84902E+02 | -1.61102E+03 | 3.86839E+03 | -6.76595E+03 | 8.64531E+03 | -8.03448E+03 | 5.35157E+03 | -2.48027E+03 | 7.57064E+02 | -1.36418E+02 | 1.09666E+01 |
| 11 | -80.012 | 1.541E+00 | -7.47029E+00 | 2.34763E+01 | -5.46919E+01 | 9.56226E+01 | -1.25809E+02 | 1.24533E+02 | -9.23865E+01 | 5.08865E+01 | -2.04398E+01 | 5.80064E+00 | -1.09927E+00 | 1.24552E-01 | -6.36908E-03 |
| 12 | -6.72808 | 6.34116E-01 | -3.42153E+00 | 9.73701E+00 | -1.84012E+01 | 2.43569E+01 | -2.31873E+01 | 1.61075E+01 | -8.2108E+00 | 3.06145E+00 | -8.23568E-01 | 1.55335E-01 | -1.94589E-02 | 1.45209E-03 | -4.9E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_e2 | focal length of element 2 |  | 2.0325 | mm | 0.01 | printed | powers P2 to P6 in the text of embodiment 3 |
| f_e4 | focal length of element 4 |  | -18.8679 | mm | 0.214 | printed | powers P2 to P6 in the text of embodiment 3 |
| f_e5 | focal length of element 5 |  | 1 | mm | 0.01 | printed | powers P2 to P6 in the text of embodiment 3 |
| f_e6 | focal length of element 6 |  | -1.0627 | mm | 0.01 | printed | powers P2 to P6 in the text of embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length and no F-number. From the table the focal length is 2.746 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
