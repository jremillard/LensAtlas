# Small camera lens, 6 elements

- lens: US12339423B2/embodiment-4
- source: US12339423B2
- example: Embodiment 4, in text.md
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
| 1 | 2.897 | 0.41 | 1.535 / 56 | element 1, asphere |
| 2 | 2.752 | 0.07 | air | asphere |
| 3 | 1.647 | 0.5 | 1.544 / 56 | element 2, asphere |
| 4 | -2.312 | 0.05 | air | asphere |
| 5 | -2.019 | 0.18 | 1.661 / 20.4 | element 3, asphere |
| 6 | infinity | 0.22 | air | asphere |
| 7 | 16.793 | 0.24 | 1.634 / 23.9 | element 4, asphere |
| 8 | 7.454 | 0.17 | air | asphere |
| 9 | -1.444 | 0.54 | 1.535 / 56 | element 5, asphere |
| 10 | -0.443 | 0.1 | air | asphere |
| 11 | infinity | 0.33 | 1.535 / 56 | element 6, asphere |
| 12 | 0.551 | 0.39 | air | asphere |
| 13 | infinity | 0.15 | 1.517 / 64.2 | filter |
| 14 | infinity | 0.68 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2.0036 | -7.85827E-02 | -8.34106E-01 | 8.94868E+00 | -5.71423E+01 | 2.26212E+02 | -5.61233E+02 | 8.45352E+02 | -7.03246E+02 | 2.46915E+02 | 0 | 0 | 0 | 0 | 0 |
| 2 | 10.5136 | -7.48897E-01 | 7.37011E-01 | -7.12169E-01 | 3.61561E+00 | -3.43459E+01 | 1.74277E+02 | -4.54494E+02 | 5.90535E+02 | -3.03193E+02 | 0 | 0 | 0 | 0 | 0 |
| 3 | -3.09864 | -4.99178E-01 | -1.95649E-03 | 4.01176E+00 | -2.81111E+01 | 1.18971E+02 | -2.92299E+02 | 4.05011E+02 | -2.85098E+02 | 7.50843E+01 | 0 | 0 | 0 | 0 | 0 |
| 4 | -4.61443 | 6.51329E-01 | -7.85967E+00 | 2.31787E+01 | 2.61537E+02 | -5.44008E+03 | 5.07369E+04 | -2.90148E+05 | 1.09E+06 | -2.74E+06 | 4.58E+06 | -4.88E+06 | 3E+06 | -8.03039E+05 | -6.49942E+03 |
| 5 | 0 | 1.42026E+00 | -1.0241E+01 | -2.24682E+01 | 1.33391E+03 | -1.73138E+04 | 1.35621E+05 | -7.15313E+05 | 2.63E+06 | -6.83E+06 | 1.25E+07 | -1.56E+07 | 1.28E+07 | -6.19E+06 | 1.33E+06 |
| 6 | -71.6111 | 8.78512E-01 | -6.80452E+00 | 3.70674E+01 | -1.79357E+02 | 7.14274E+02 | -1.88692E+03 | 1.23083E+03 | 1.28258E+04 | -5.97497E+04 | 1.38E+05 | -1.94506E+05 | 1.69334E+05 | -8.40803E+04 | 1.82928E+04 |
| 7 | -89.3713 | -8.9482E-02 | -1.93551E+00 | 5.99723E+00 | -1.0164E+01 | 6.50701E+00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | -6.11068E-01 | 9.40644E+00 | -1.19883E+02 | 8.99188E+02 | -4.54988E+03 | 1.61504E+04 | -4.08652E+04 | 7.40978E+04 | -9.58367E+04 | 8.69767E+04 | -5.35952E+04 | 2.11053E+04 | -4.71633E+03 | 4.44603E+02 |
| 9 | -97.9147 | -3.45588E+00 | 4.63035E+01 | -4.26567E+02 | 2.71843E+03 | -1.23447E+04 | 4.04175E+04 | -9.61306E+04 | 1.66714E+05 | -2.10124E+05 | 1.89883E+05 | -1.19557E+05 | 4.96822E+04 | -1.22209E+04 | 1.34521E+03 |
| 10 | -5.50428 | -2.34205E+00 | 2.10261E+01 | -1.34629E+02 | 5.9733E+02 | -1.88506E+03 | 4.30169E+03 | -7.16691E+03 | 8.75816E+03 | -7.82789E+03 | 5.04788E+03 | -2.28072E+03 | 6.83062E+02 | -1.21442E+02 | 9.67565E+00 |
| 11 | -80.012 | 1.61606E+00 | -8.32726E+00 | 2.62169E+01 | -6.00221E+01 | 1.02744E+02 | -1.3224E+02 | 1.27884E+02 | -9.25244E+01 | 4.96207E+01 | -1.93865E+01 | 5.3501E+00 | -9.86535E-01 | 1.08907E-01 | -5.43623E-03 |
| 12 | -6.65677 | 5.64291E-01 | -2.96567E+00 | 8.07775E+00 | -1.47714E+01 | 1.91314E+01 | -1.79684E+01 | 1.23815E+01 | -6.28184E+00 | 2.33619E+00 | -6.27705E-01 | 1.1836E-01 | -1.48328E-02 | 1.10784E-03 | -3.7E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_e2 | focal length of element 2 |  | 1.845 | mm | 0.01 | printed | powers P2 to P6 in the text of embodiment 4 |
| f_e4 | focal length of element 4 |  | -21.2766 | mm | 0.272 | printed | powers P2 to P6 in the text of embodiment 4 |
| f_e5 | focal length of element 5 |  | 1 | mm | 0.01 | printed | powers P2 to P6 in the text of embodiment 4 |
| f_e6 | focal length of element 6 |  | -1.0256 | mm | 0.01 | printed | powers P2 to P6 in the text of embodiment 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length and no F-number. From the table the focal length is 2.730 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
