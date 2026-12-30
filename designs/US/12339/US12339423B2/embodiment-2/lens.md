# Small camera lens, 6 elements

- lens: US12339423B2/embodiment-2
- source: US12339423B2
- example: Embodiment 2, in text.md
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
| 1 | 2.819 | 0.35 | 1.535 / 56 | element 1, asphere |
| 2 | 2.697 | 0.1 | air | asphere |
| 3 | 1.813 | 0.5 | 1.544 / 56 | element 2, asphere |
| 4 | -2.724 | 0.13 | air | asphere |
| 5 | -2.074 | 0.17 | 1.651 / 21.5 | element 3, asphere |
| 6 | infinity | 0.15 | air | asphere |
| 7 | 5.146 | 0.26 | 1.615 / 25.9 | element 4, asphere |
| 8 | 3.51 | 0.18 | air | asphere |
| 9 | -1.268 | 0.52 | 1.535 / 56 | element 5, asphere |
| 10 | -0.431 | 0.1 | air | asphere |
| 11 | 9 | 0.4 | 1.535 / 56 | element 6, asphere |
| 12 | 0.515 | 0.42 | air | asphere |
| 13 | infinity | 0.15 | 1.517 / 64.2 | filter |
| 14 | infinity | 0.62 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.76957 | -1.15653E-01 | -3.29877E-01 | 5.11697E+00 | -4.79452E+01 | 2.5086E+02 | -7.66298E+02 | 1.35784E+03 | -1.29188E+03 | 5.10349E+02 | 0 | 0 | 0 | 0 | 0 |
| 2 | 10.0858 | -5.01731E-01 | -4.5895E-01 | 1.65453E+00 | 6.0669E+00 | -8.09207E+01 | 3.60128E+02 | -8.21028E+02 | 9.51283E+02 | -4.43478E+02 | 0 | 0 | 0 | 0 | 0 |
| 3 | -3.78624 | -2.58013E-01 | -1.2194E-01 | -4.29623E+00 | 3.86274E+01 | -1.78922E+02 | 5.13004E+02 | -8.79571E+02 | 8.1819E+02 | -3.16784E+02 | 0 | 0 | 0 | 0 | 0 |
| 4 | -4.61443 | 1.6822E-01 | -2.7686E+00 | 3.03814E+01 | -2.50211E+02 | 1.40823E+03 | -5.52386E+03 | 1.54553E+04 | -3.12389E+04 | 4.56914E+04 | -4.78654E+04 | 3.49839E+04 | -1.69286E+04 | 4.87075E+03 | -6.30503E+02 |
| 5 | 0 | 1.39325E+00 | -7.34757E+00 | -7.84373E+01 | 2.10784E+03 | -2.55456E+04 | 2.00046E+05 | -1.091E+06 | 4.2E+06 | -1.17E+07 | 2.32E+07 | -3.21E+07 | 2.96E+07 | -1.62E+07 | 4.02E+06 |
| 6 | -71.6111 | 1.26231E+00 | -6.20477E+00 | -1.21021E+00 | 1.86582E+02 | -1.22817E+03 | 3.88306E+03 | -3.12806E+03 | -2.5172E+04 | 1.19892E+05 | -2.73997E+05 | 3.78674E+05 | -3.21506E+05 | 1.54835E+05 | -3.24423E+04 |
| 7 | -89.3713 | 8.34969E-02 | -4.30733E+00 | 2.95262E+01 | -1.75731E+02 | 1.00274E+03 | -5.39948E+03 | 2.45605E+04 | -8.59953E+04 | 2.2036E+05 | -4.00734E+05 | 5.00357E+05 | -4.06325E+05 | 1.92743E+05 | -4.04419E+04 |
| 8 | 0 | -6.5393E-01 | 1.28338E+01 | -1.94131E+02 | 1.67184E+03 | -9.50915E+03 | 3.76952E+04 | -1.07092E+05 | 2.20967E+05 | -3.31485E+05 | 3.5742E+05 | -2.69461E+05 | 1.34619E+05 | -3.99837E+04 | 5.33845E+03 |
| 9 | -97.9147 | -3.59203E+00 | 5.3317E+01 | -4.93216E+02 | 3.02737E+03 | -1.29277E+04 | 3.92413E+04 | -8.59606E+04 | 1.37163E+05 | -1.59548E+05 | 1.33854E+05 | -7.88472E+04 | 3.09134E+04 | -7.23451E+03 | 7.63453E+02 |
| 10 | -5.81347 | -2.90969E+00 | 2.75503E+01 | -1.83283E+02 | 8.39197E+02 | -2.70112E+03 | 6.20894E+03 | -1.03179E+04 | 1.24904E+04 | -1.10121E+04 | 6.98991E+03 | -3.10684E+03 | 9.15771E+02 | -1.60411E+02 | 1.26086E+01 |
| 11 | -80.012 | 1.41239E+00 | -7.69685E+00 | 2.5244E+01 | -5.89136E+01 | 1.01705E+02 | -1.31784E+02 | 1.28801E+02 | -9.47939E+01 | 5.20639E+01 | -2.09478E+01 | 5.97585E+00 | -1.14124E+00 | 1.30522E-01 | -6.74413E-03 |
| 12 | -6.86853 | 5.38386E-01 | -2.95848E+00 | 8.3057E+00 | -1.52994E+01 | 1.97122E+01 | -1.83068E+01 | 1.24433E+01 | -6.22377E+00 | 2.28222E+00 | -6.04859E-01 | 1.12532E-01 | -1.39161E-02 | 1.02558E-03 | -3.4E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_e2 | focal length of element 2 |  | 2.0747 | mm | 0.01 | printed | powers P2 to P6 in the text of embodiment 2 |
| f_e4 | focal length of element 4 |  | -18.8679 | mm | 0.214 | printed | powers P2 to P6 in the text of embodiment 2 |
| f_e5 | focal length of element 5 |  | 1 | mm | 0.01 | printed | powers P2 to P6 in the text of embodiment 2 |
| f_e6 | focal length of element 6 |  | -1.0341 | mm | 0.01 | printed | powers P2 to P6 in the text of embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length and no F-number. From the table the focal length is 2.701 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
