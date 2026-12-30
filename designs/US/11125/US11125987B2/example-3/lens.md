# Projection zoom lens with an image inside, 23 elements, 1 to 1.27 mm, f/2 to 2.23

- lens: US11125987B2/example-3
- source: US11125987B2
- example: Example 3, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.27
- f_number: 2 to 2.23
- half_field_deg: 70.5 to 66.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 23 elements with 6 aspheric surfaces. The
focal length is 1 to 1.27 mm at f/2 to 2.23, with a half field of 70.5 to 66.1 degrees. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 36.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d10 | d12 | d26 | d30 | d33 | d35 | d41 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 70.5 | 0.6477 | 4.8671 | 0.2243 | 6.0372 | 4.9052 | 0.2512 | 2.5115 | 0.0493 | 117.6 |
| 2 | 1.27 | 2.23 | 66.1 | 0.6477 | 4.8671 | 0.2243 | 1.8345 | 6.2765 | 1.736 | 0.4146 | 3.4928 | 117.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.1367 | 0.8176 | 1.53158 / 55.08 | asphere |
| 2 | -5.9086 | 2.7573 | air | asphere |
| 3 | 16.363 | 0.4922 | 1.8919 / 37.13 |  |
| 4 | 4.6563 | 1.348 | air |  |
| 5 | 7.9978 | 0.2707 | 1.83481 / 42.72 |  |
| 6 | 3.7275 | 3.5479 | air |  |
| 7 | -6.2711 | 1.6642 | 1.5168 / 64.20 |  |
| 8 | 26.183 | d8 | air |  |
| 9 | -19.0424 | 0.797 | 1.6779 / 55.34 |  |
| 10 | -7.9136 | d10 | air |  |
| 11 | -12.8138 | 1.325 | 1.48749 / 70.24 |  |
| 12 | -6.8711 | d12 | air |  |
| 13 | 12.4068 | 0.7496 | 1.80518 / 25.46 |  |
| 14 | 54.8174 | 9.7341 | air |  |
| 15 | 11.9584 | 1.6761 | 1.497 / 81.61 |  |
| 16 | -36.0066 | 0.0784 | air |  |
| 17 | -38.4479 | 1.9185 | 1.6516 / 58.55 |  |
| 18 | -6.5933 | 0.2462 | 1.80518 / 25.42 |  |
| 19 | 6.7713 | 4.054 | 1.497 / 81.61 |  |
| 20 | -8.3411 | 0.0494 | air |  |
| 21 | -13.4619 | 1.1069 | 1.51007 / 56.24 | asphere |
| 22 | -7.7236 | 12.7933 | air | asphere |
| 23 | 8.6465 | 2.3997 | 1.56106 / 62.61 |  |
| 24 | 12.1798 | 8.9559 | air |  |
| 25 | -7.1214 | 1.1625 | 1.51007 / 56.24 | asphere |
| 26 | -7.4606 | d26 | air | asphere |
| 27 | 21.0363 | 1.7738 | 1.7725 / 49.60 |  |
| 28 | -20.2628 | 0.3188 | air |  |
| 29 | -14.8292 | 0.5036 | 1.56384 / 60.67 |  |
| 30 | -21.4743 | d30 | air |  |
| 31 | 18.6315 | 0.2461 | 1.84666 / 23.78 |  |
| 32 | 5.0391 | 2.2903 | 1.70154 / 41.24 |  |
| 33 | -12.5704 | d33 | air |  |
| 34 | -16.8265 | 0.4575 | 1.84666 / 23.78 |  |
| 35 | -76.2847 | d35 | air |  |
| 36 | infinity | 1.9063 | air | stop |
| 37 | -4.654 | 0.2461 | 1.7859 / 44.20 |  |
| 38 | 6.8847 | 1.0459 | 1.59282 / 68.62 |  |
| 39 | -7.7923 | 1.2221 | air |  |
| 40 | 86.9565 | 2.8849 | 1.497 / 81.61 |  |
| 41 | -6.0397 | d41 | air |  |
| 42 | 12.1541 | 0.9257 | 1.80518 / 25.46 |  |
| 43 | -96.5327 | 3.0999 | air |  |
| 44 | infinity | 6.1507 | 1.51633 / 64.14 | plane plate |
| 45 | infinity | -0.0321 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.65235311 | 6.28167718E-02 | -7.22236886E-03 | -1.97292845E-03 | 5.87247823E-04 | -1.31057032E-05 | -1.34227105E-05 | 1.41654302E-06 | 1.30512476E-07 | -2.77058167E-08 | -1.58095144E-10 | 2.66837336E-10 | -7.62558507E-12 | -1.41077777E-12 | 6.75978883E-14 | 3.9352073E-15 | -2.39879466E-16 | -4.55503389E-18 | 3.21785134E-19 |
| 2 | -5.8017868 | 6.32597846E-02 | -1.48497015E-02 | 3.61022289E-03 | -1.15332062E-03 | 2.39253249E-04 | -2.01492385E-05 | -1.42630445E-06 | 4.42053753E-07 | -3.13312993E-08 | 1.60211715E-11 | 1.73947943E-10 | -1.59121985E-11 | -1.43983112E-12 | 4.98913078E-13 | -4.88867984E-14 | 2.36505754E-15 | -6.2969154E-17 | 8.72574658E-19 |
| 21 | -1.363354739 | 4.97537223E-17 | 2.96546426E-03 | -2.60002821E-03 | 5.47108424E-04 | -2.3250706E-04 | 9.25000766E-04 | -6.61993509E-04 | 9.81406153E-05 | 6.27601842E-05 | -2.4215745E-05 | -4.26824378E-07 | 1.47639244E-06 | -1.63664457E-07 | -3.29706384E-08 | 7.17470692E-09 | 3.20228857E-11 | -9.22081587E-11 | 5.60933258E-12 |
| 22 | 0.26695016 | 9.63501905E-18 | 4.02339234E-03 | -2.61194337E-03 | 7.93482557E-04 | -3.7560289E-04 | 8.12845562E-04 | -5.12226125E-04 | 4.73910239E-05 | 6.05262308E-05 | -1.93989612E-05 | -9.90048942E-07 | 1.28083833E-06 | -1.2134226E-07 | -2.95856848E-08 | 5.81773026E-09 | 5.25576165E-11 | -7.48740189E-11 | 4.4223722E-12 |
| 25 | 0.15305757 | -8.31098163E-19 | 7.94055442E-04 | 6.89001429E-04 | -1.59629068E-04 | -3.95942952E-05 | 1.76449552E-05 | 9.20757718E-07 | -8.1365328E-07 | -2.00349896E-09 | 1.99608545E-08 | -2.253465E-10 | -2.65583265E-10 | 2.29876038E-12 | 1.56675644E-12 | 0 | 0 | 0 | 0 |
| 26 | 0.08988549 | -5.67685505E-19 | 6.80337492E-04 | 3.79834459E-04 | -5.79336138E-05 | -2.43764241E-05 | 5.32972321E-06 | 1.60550776E-06 | -3.00670671E-07 | -6.24590134E-08 | 1.09141126E-08 | 1.17741477E-09 | -2.10385072E-10 | -8.45504935E-12 | 1.60590486E-12 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 1 | mm | 0.004 | printed | Table 11 |
| f_2 | focal length (absolute value) | position 2 | 1.27 | mm | 0.00508 | printed | Table 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
