# Miniature camera lens, 5 elements, 5.135 mm, f/2.4

- lens: US9279957B2/example-11
- source: US9279957B2
- example: Example 11, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.135
- f_number: 2.4
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 5.135
mm at f/2.4, with a half field of 34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.50314 | 0.535 | 1.53049 / 56.50 | element 1, asphere |
| 3 | 628.41695 | 0.115 | air | asphere |
| 4 | -4.44531 | 0.37 | 1.62272 / 23.21 | element 2, asphere |
| 5 | -62.81988 | 0.637 | air | asphere |
| 6 | -4.17719 | 0.469 | 1.58023 / 35.97 | element 3, asphere |
| 7 | -6.40179 | 0.594 | air | asphere |
| 8 | -104.73546 | 0.424 | 1.63400 / 23.43 | element 4, asphere |
| 9 | -6.00379 | 0.4 | air | asphere |
| 10 | -15.12220 | 0.684 | 1.53001 / 56.56 | element 5, asphere |
| 11 | 2.46325 | 0.49 | air | asphere |
| 12 | infinity | 0.21 | 1.51633 / 64.14 | filter or cover glass |
| 13 | infinity | 0.394 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -21.365693 | 4.6608762E-01 | 6.226417E+00 | -5.0423972E+01 | 1.8137743E+02 | -3.5004843E+02 | 2.8350045E+02 | 1.9307054E+02 | -6.3169709E+02 | 4.6265769E+02 | 1.6287253E+01 | -1.7236525E+02 | 6.1029992E+01 |
| 3 | 8.424346 | -3.8974648E-01 | 4.4559307E+00 | -2.4151496E+01 | 7.2871768E+01 | -1.1195508E+02 | 1.2462216E+01 | 2.7229728E+02 | -4.8435836E+02 | 3.4877314E+02 | -5.0089208E+01 | -6.8013251E+01 | 2.7966323E+01 |
| 4 | -17.620841 | -5.293198E-02 | 6.2703036E-01 | 1.0545577E+01 | -1.1445553E+02 | 5.0392311E+02 | -1.1949911E+03 | 1.4744707E+03 | -4.0454823E+02 | -1.4221313E+03 | 2.103849E+03 | -1.2376242E+03 | 2.8052258E+02 |
| 5 | -0.07392861 | 7.2695152E-01 | -6.9511296E+00 | 4.2467376E+01 | -1.6371076E+02 | 4.2768735E+02 | -7.4859151E+02 | 7.707798E+02 | -1.6831315E+02 | -7.0520258E+02 | 1.0071072E+03 | -5.9028661E+02 | 1.3453911E+02 |
| 6 | -25.76074 | -1.3047327E-01 | 2.4330135E+00 | -1.722629E+01 | 5.861431E+01 | -1.1773102E+02 | 1.3432269E+02 | -3.9494616E+01 | -1.2881457E+02 | 2.2213602E+02 | -1.6988467E+02 | 6.6524528E+01 | -1.0820674E+01 |
| 7 | -7.7752965 | 1.8648074E-01 | -4.3671603E-01 | -2.035402E+00 | 1.3278377E+01 | -3.651198E+01 | 5.2998878E+01 | -3.064348E+01 | -2.1830861E+01 | 5.2017462E+01 | -3.9148179E+01 | 1.4133341E+01 | -2.0643976E+00 |
| 8 | -0.34411762 | 1.7506684E+00 | -8.8378884E+00 | 2.6904187E+01 | -5.2233138E+01 | 6.1068047E+01 | -3.7054091E+01 | 1.5832337E+00 | 1.4039265E+01 | -9.3393438E+00 | 2.1834569E+00 | 5.7083905E-02 | -7.3356919E-02 |
| 9 | -1.20717889 | 2.3613459E+00 | -7.9481912E+00 | 1.3125291E+01 | -1.1158499E+01 | 2.0825154E+00 | 3.460501E+00 | -7.748113E-03 | -4.971904E+00 | 5.018595E+00 | -2.3388096E+00 | 5.523098E-01 | -5.3575879E-02 |
| 10 | 3.7225205 | 1.3643615E+00 | -2.6424994E+00 | -6.4556732E+00 | 3.0542833E+01 | -5.1745586E+01 | 4.8761547E+01 | -2.7217236E+01 | 8.2753322E+00 | -6.5126134E-01 | -4.0676099E-01 | 1.3421928E-01 | -1.3122928E-02 |
| 11 | -5.0651215 | 2.7621535E-01 | -8.3109265E-01 | -9.3114867E-01 | 5.2125282E+00 | -7.7790765E+00 | 5.9569451E+00 | -2.2931301E+00 | 9.7168883E-02 | 3.1712682E-01 | -1.4398589E-01 | 2.7639801E-02 | -2.0727099E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.135 | mm | 0.0205 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 0.92 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
