# Projection zoom lens with an image inside, 22 elements, 1 to 1.15 mm, f/2.4 to 2.57

- lens: US11125987B2/example-1
- source: US11125987B2
- example: Example 1, in text.md
- type: projection lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.15
- f_number: 2.4 to 2.57
- half_field_deg: 70.6 to 68
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 22 elements with 6 aspheric surfaces. The
focal length is 1 to 1.15 mm at f/2.4 to 2.57, with a half field of 70.6 to 68 degrees. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 34.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d10 | d12 | d24 | d26 | d31 | d33 | d39 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.4 | 70.6 | 1.2964 | 0.5702 | 4.8829 | 2.2522 | 4.1511 | 0.2471 | 2.3589 | 0.5768 | 118.1 |
| 2 | 1.15 | 2.57 | 68 | 1.2964 | 0.5702 | 4.8829 | 0.1237 | 4.5214 | 1.0607 | 1.1004 | 2.7799 | 118.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.1171 | 0.9876 | 1.53158 / 55.08 | asphere |
| 2 | -6.1286 | 1.9754 | air | asphere |
| 3 | 12.7987 | 0.4161 | 1.8919 / 37.13 |  |
| 4 | 4.4414 | 1.6697 | air |  |
| 5 | 13.9952 | 0.2469 | 1.83481 / 42.74 |  |
| 6 | 3.4812 | 2.7239 | air |  |
| 7 | -5.8928 | 1.5986 | 1.58913 / 61.13 |  |
| 8 | -8.6795 | d8 | air |  |
| 9 | -5.6633 | 1.0383 | 1.48749 / 70.44 |  |
| 10 | -9.4812 | d10 | air |  |
| 11 | 161.7491 | 1.0511 | 1.48749 / 70.44 |  |
| 12 | -7.0206 | d12 | air |  |
| 13 | 14.9687 | 0.4847 | 1.84666 / 23.78 |  |
| 14 | infinity | 10.2995 | air |  |
| 15 | 9.0649 | 2.4529 | 1.58913 / 61.13 |  |
| 16 | -7.6579 | 0.2716 | 1.84666 / 23.78 |  |
| 17 | 6.3649 | 3.1406 | 1.497 / 81.61 |  |
| 18 | -8.235 | 0.0496 | air |  |
| 19 | -13.7744 | 0.8098 | 1.51007 / 56.24 | asphere |
| 20 | -7.8718 | 4.9303 | air | asphere |
| 21 | 7.3739 | 1.2639 | 1.5168 / 64.20 |  |
| 22 | 12.0165 | 16.9122 | air |  |
| 23 | -7.3414 | 1.0625 | 1.51007 / 56.24 | asphere |
| 24 | -7.9904 | d24 | air | asphere |
| 25 | 20.3292 | 1.4204 | 1.804 / 46.53 |  |
| 26 | -24.7536 | d26 | air |  |
| 27 | 15.2331 | 0.2469 | 1.84666 / 23.78 |  |
| 28 | 4.7213 | 1.5212 | 1.60562 / 43.71 |  |
| 29 | -52.7398 | 1.3579 | air |  |
| 30 | -85.7027 | 0.7103 | 1.54814 / 45.78 |  |
| 31 | -8.5663 | d31 | air |  |
| 32 | -10.8725 | 0.2639 | 1.80518 / 25.46 |  |
| 33 | -32.0118 | d33 | air |  |
| 34 | infinity | 3.2819 | air | stop |
| 35 | -3.7018 | 0.2346 | 1.7725 / 49.60 |  |
| 36 | 8.1759 | 1.3247 | 1.497 / 81.61 |  |
| 37 | -5.7593 | 0.0639 | air |  |
| 38 | 45.1501 | 1.9373 | 1.497 / 81.61 |  |
| 39 | -4.7756 | d39 | air |  |
| 40 | 14.8111 | 0.9341 | 1.84666 / 23.78 |  |
| 41 | -57.3949 | 2.9628 | air |  |
| 42 | infinity | 6.4318 | 1.51633 / 64.14 | plane plate |
| 43 | infinity | 0.0528 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.621827693 | 6.29847256E-02 | -6.07114974E-03 | -2.49430836E-03 | 6.75936632E-04 | -5.30713379E-06 | -1.84127708E-05 | 1.78330254E-06 | 2.21353736E-07 | -4.21210231E-08 | -6.68398829E-10 | 4.73570231E-10 | -1.14202018E-11 | -2.89669084E-12 | 1.33417176E-13 | 9.31581825E-15 | -5.65279412E-16 | -1.2414423E-17 | 8.8746339E-19 |
| 2 | -2.53558072 | 6.81089619E-02 | -1.59175543E-02 | 4.6900112E-03 | -1.43120055E-03 | 2.53800514E-04 | -2.21588237E-05 | -5.99638945E-07 | 5.05694987E-07 | -6.52777517E-08 | 1.18215568E-09 | 4.95578965E-10 | -3.31787875E-11 | -3.76328164E-12 | 8.25297411E-13 | -7.31949056E-14 | 3.81336339E-15 | -1.15203168E-16 | 1.60515457E-18 |
| 19 | -2.58584455 | -1.00924906E-03 | 5.02878734E-03 | -1.03334134E-02 | 1.2342709E-02 | -6.7654127E-03 | 1.64363671E-03 | -4.27522367E-06 | -7.54942636E-05 | 4.38375676E-06 | 3.90159123E-06 | -5.92279086E-07 | -1.81514715E-08 | -2.49665079E-08 | 9.52673083E-09 | 1.47488357E-09 | -1.04665821E-09 | 1.65810693E-10 | -8.91943139E-12 |
| 20 | 0.50000028 | -4.90304366E-04 | 2.8279328E-03 | -1.88173717E-03 | 2.42428281E-03 | -3.2177854E-04 | -5.65817329E-04 | 2.72616294E-04 | -3.64888907E-05 | -4.75400762E-07 | -7.48569418E-07 | 1.97335531E-07 | 7.45023992E-08 | -2.11093253E-08 | 2.08580854E-09 | -6.57873841E-10 | 1.46043799E-10 | -8.52465455E-12 | -1.94093775E-13 |
| 23 | 0.12315934 | -2.58060006E-19 | 1.84642864E-03 | 8.80805838E-05 | -5.95714796E-05 | -8.57628099E-06 | 1.99511407E-06 | 6.55881835E-07 | 3.467281E-08 | -3.19069474E-08 | -4.54677608E-09 | 7.07111118E-10 | 1.08958494E-10 | -5.6537722E-12 | -8.01500699E-13 | 0 | 0 | 0 | 0 |
| 24 | 0.01078697 | -5.06955902E-19 | 1.38113262E-03 | 2.66745118E-05 | -2.7335745E-06 | -8.90969848E-06 | -3.09156386E-06 | 1.53952E-06 | 1.38663908E-07 | -7.75543484E-08 | -2.13823012E-09 | 1.57572348E-09 | 6.20706586E-12 | -1.13894991E-11 | 9.04628764E-14 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 |
| f_2 | focal length | position 2 | 1.15 | mm | 0.0046 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
