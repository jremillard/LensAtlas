# Projection lens with an image inside, 19 elements, 1 mm, f/1.6

- lens: US11125987B2/example-4
- source: US11125987B2
- example: Example 4, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 1.6
- half_field_deg: 70.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 19 elements with 6 aspheric surfaces. The
focal length is 1 mm at f/1.6, with a half field of 70.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 121.5 from surface 1.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.6421 | 0.85 | 1.53158 / 55.08 | asphere |
| 2 | -7.5271 | 3.1958 | air | asphere |
| 3 | 14.9668 | 0.3862 | 1.834 / 37.16 |  |
| 4 | 4.5208 | 2.2377 | air |  |
| 5 | 27.6678 | 0.2833 | 1.83481 / 42.74 |  |
| 6 | 4.1883 | 4.8243 | air |  |
| 7 | -5.7016 | 2.5745 | 1.60311 / 60.64 |  |
| 8 | -9.9946 | 0.5245 | air |  |
| 9 | infinity | 1.931 | 1.48749 / 70.44 |  |
| 10 | -7.8255 | 0.7814 | air |  |
| 11 | 14.1336 | 1.0876 | 1.80518 / 25.46 |  |
| 12 | 63.7 | 11.0847 | air |  |
| 13 | 12.1735 | 3.178 | 1.58313 / 59.37 |  |
| 14 | -6.781 | 0.2704 | 1.84667 / 23.79 |  |
| 15 | -36.3213 | 0.0521 | air |  |
| 16 | 241.8881 | 0.2912 | 1.84667 / 23.79 |  |
| 17 | 6.9463 | 3.5729 | 1.48749 / 70.44 |  |
| 18 | -9.8058 | 0.129 | air |  |
| 19 | -11.506 | 1.0555 | 1.51007 / 56.24 | asphere |
| 20 | -6.1662 | 14.053 | air | asphere |
| 21 | 34.8814 | 2.4001 | 1.5168 / 64.20 |  |
| 22 | -17.1497 | 9.563 | air |  |
| 23 | -6.4031 | 1.0297 | 1.51007 / 56.24 | asphere |
| 24 | -6.0658 | 4.9928 | air | asphere |
| 25 | 26.7859 | 2.4816 | 1.83481 / 42.74 |  |
| 26 | -7.8875 | 0.2859 | 1.80518 / 25.46 |  |
| 27 | -18.9984 | 5.2529 | air |  |
| 28 | infinity | 0.8961 | air | stop |
| 29 | -4.3651 | 0.3088 | 1.84667 / 23.79 |  |
| 30 | 16.4918 | 0.0327 | air |  |
| 31 | 20.471 | 1.8616 | 1.48749 / 70.44 |  |
| 32 | -5.5387 | 2.0118 | air |  |
| 33 | infinity | 1.8111 | 1.48749 / 70.44 |  |
| 34 | -6.6604 | 0.0517 | air |  |
| 35 | 10.6558 | 1.2333 | 1.80518 / 25.46 |  |
| 36 | infinity | 3.1304 | air |  |
| 37 | infinity | 7.7488 | 1.5168 / 64.20 | plane plate |
| 38 | infinity | 0.0243 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.545267068 | 4.20141419E-02 | 3.83401905E-04 | -2.28614628E-03 | 2.37427024E-04 | 4.42291241E-05 | -8.06433115E-06 | -4.32899315E-07 | 1.45530628E-07 | -3.87954525E-13 | -1.5192827E-09 | 4.30566893E-11 | 9.3314381E-12 | -4.38632086E-13 | -3.09429936E-14 | 1.95530167E-15 | 3.73563462E-17 | -3.45619172E-18 | 2.85503388E-20 |
| 2 | -3.44407384 | 5.09753449E-02 | -1.92007256E-02 | 1.20973831E-02 | -4.78431471E-03 | 8.60802613E-04 | -2.90247736E-05 | -1.19332641E-05 | 1.51307299E-06 | -8.26438332E-08 | 1.57518156E-08 | -9.85015115E-10 | -2.66810142E-10 | 5.00589447E-12 | 9.59285675E-12 | -1.41484921E-12 | 8.38120992E-14 | -2.04244762E-15 | 1.02789777E-17 |
| 19 | -6.00000016 | 0 | 1.10852154E-03 | -4.50830699E-04 | 1.94657228E-04 | -8.39304612E-05 | -9.27765144E-07 | 1.20275173E-05 | -2.5507459E-06 | -5.47904033E-07 | 2.13416439E-07 | 4.36721533E-09 | -6.57805459E-09 | 4.02988951E-10 | 2.83212644E-11 | -1.20815304E-11 | 2.61947711E-12 | 9.92740133E-14 | -4.12778187E-14 |
| 20 | -0.384802179 | 0 | 1.2386009E-03 | 8.99096051E-04 | -1.42654713E-04 | -1.77900437E-04 | 3.33425281E-05 | 2.49899934E-05 | -5.94909802E-06 | -2.07688874E-06 | 5.6581562E-07 | 1.02673047E-07 | -3.04767789E-08 | -2.99007331E-09 | 9.43255389E-10 | 4.74073764E-11 | -1.56538451E-11 | -3.15567786E-13 | 1.08066346E-13 |
| 23 | 0.0004605 | 0 | 1.02071784E-03 | 8.49464954E-04 | -1.485731E-04 | -7.53650493E-05 | 2.68551349E-05 | 8.02283233E-08 | -1.69342095E-06 | 4.07440973E-07 | 1.82628814E-08 | -2.94419636E-08 | 2.88639069E-09 | 9.72706622E-10 | -1.53799029E-10 | -1.60860373E-11 | 3.17857109E-12 | 1.08214735E-13 | -2.47922821E-14 |
| 24 | -0.005484535 | 0 | 1.30505079E-03 | 9.89539082E-05 | 1.21055547E-04 | -2.28807666E-05 | -2.66169782E-05 | 6.21121524E-06 | 2.17984191E-06 | -6.57515232E-07 | -8.68801124E-08 | 3.60257401E-08 | 1.36306082E-09 | -1.08336006E-09 | 1.36704449E-11 | 1.69896615E-11 | -7.31897022E-13 | -1.08770119E-13 | 6.95076247E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- Printed with a fault: "9.3314381" is read as 9.33143810.
- The table was read by an AI from the text of the patent and traced before it was taken.
