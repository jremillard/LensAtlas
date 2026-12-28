# Wide-angle lens, 8 elements, 2.43 mm, f/2.3

- lens: US9927607B2/example-1
- source: US9927607B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.43
- f_number: 2.3
- half_field_deg: 56
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 8 elements and 6 aspheric surfaces. The focal length is 2.43 mm at f/2.3, with a half field of
56 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.2314 | 1.8637 | 1.91082 / 35.25 | element 1 |
| 2 | 3.8194 | 1.9338 | air |  |
| 3 | -60.9293 | 1.6693 | 1.53112 / 55.3 | element 2, asphere |
| 4 | 3.2564 | 1.6898 | air | asphere |
| 5 | 71.6839 | 2.7142 | 1.59551 / 39.26 | element 3 |
| 6 | -5.788 | 1.425 | air |  |
| 7 | infinity | 0.6929 | air | stop |
| 8 | -19.5999 | 1.2026 | 1.53112 / 55.3 | element 4, asphere |
| 9 | -8.4649 | 0.3636 | air | asphere |
| 10 | 8.3654 | 1.6999 | 1.603 / 65.44 | element 5 |
| 11 | -4.37 | 0.5179 | 1.62004 / 36.3 | element 6 |
| 12 | -156.8066 | 0.178 | air |  |
| 13 | 4.8984 | 1.9486 | 1.53112 / 55.3 | element 7, asphere |
| 14 | -3.5831 | 0.1917 | air | asphere |
| 15 | -4.6943 | 0.5 | 1.94595 / 17.98 | element 8 |
| 16 | -37.3786 | 3.3164 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -2818.6363 | 7.7513164E-18 | 1.5952739E-02 | -2.002847E-03 | -1.1327285E-03 | -1.2200217E-04 | 2.3648484E-04 | 1.8647262E-05 |
| 4 | -0.00705754 | -1.4649663E-17 | 2.937046E-02 | -9.5792561E-03 | 4.8730996E-03 | -1.1064831E-04 | -2.3421883E-03 | -1.7284915E-04 |
| 8 | -429.30595 | -2.4122447E-17 | -9.6017571E-03 | 7.7744727E-04 | 8.7364331E-04 | -4.1880749E-04 | 3.705468E-04 | -1.2660916E-04 |
| 9 | 11.012454 | 9.9116203E-19 | -4.533119E-03 | 1.1664655E-03 | -6.870728E-04 | -1.7788826E-04 | 3.2904052E-04 | 7.7666078E-06 |
| 13 | -0.36383006 | 9.2720122E-19 | -2.6687244E-03 | -1.7473567E-03 | 7.0807967E-04 | 6.7913701E-04 | -1.4972528E-04 | -2.8421741E-04 |
| 14 | -0.03771986 | -7.5132592E-19 | 9.6804577E-03 | 1.4739138E-03 | -5.9246451E-03 | 3.3455136E-04 | 3.4673857E-03 | -1.1806339E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -3.4522295E-05 | -1.5920973E-06 | 3.7327513E-06 | 1.1237555E-07 | -2.9020024E-07 | -4.7808421E-09 | 1.4243196E-08 |
| 4 | 9.6145523E-04 | 6.903079E-05 | -2.2596681E-04 | -1.1181268E-05 | 2.8463882E-05 | 1.0629375E-06 | -1.9320081E-06 |
| 8 | -1.0828421E-04 | 1.6626276E-05 | 1.3956582E-05 | -1.0116301E-06 | -1.0053561E-06 | 3.4479138E-08 | 4.1347297E-08 |
| 9 | -3.8755097E-05 | -1.5355398E-06 | 2.7897058E-06 | 1.6384513E-07 | -1.2992408E-07 | -8.1749629E-09 | 3.6562143E-09 |
| 13 | -1.5357255E-05 | 7.2808664E-05 | 1.8617467E-05 | -1.133301E-05 | -4.4839167E-06 | 1.068783E-06 | 5.0779943E-07 |
| 14 | -1.5623182E-03 | -3.8373824E-06 | 4.264715E-04 | 3.7792017E-07 | -7.0097173E-05 | -2.8993305E-08 | 6.8392332E-06 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 1.1316055E-10 | -3.8760369E-10 | -1.1474337E-12 | 4.4276129E-12 |
| 4 | -5.4639262E-08 | 6.4474653E-08 | 1.1705317E-09 | -7.6025529E-10 |
| 8 | -6.2534748E-10 | -9.0902317E-10 | 4.721207E-12 | 8.2956979E-12 |
| 9 | 2.0395591E-10 | -5.6363104E-11 | -2.0579861E-12 | 3.5922342E-13 |
| 13 | -5.5850762E-08 | -2.8281695E-08 | 1.2409992E-09 | 6.2322479E-10 |
| 14 | 1.6894167E-09 | -3.6481685E-07 | -4.9049495E-11 | 8.2015205E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.43 | mm | 0.00972 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
