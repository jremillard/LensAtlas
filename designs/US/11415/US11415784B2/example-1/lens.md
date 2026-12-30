# Projection zoom lens with an image inside, 25 elements, 3.93 to 4.32 mm, f/2.4 to 2.5

- lens: US11415784B2/example-1
- source: US11415784B2
- example: Example 1, in text.md
- type: projection lens
- elements: 25
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 3.93 to 4.32
- f_number: 2.4 to 2.5
- half_field_deg: 68.5 to 66.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Imagaing optical system,
projection display device, and imaging apparatus". It has 25 elements with 4 aspheric surfaces. The
focal length is 3.93 to 4.32 mm at f/2.4 to 2.5, with a half field of 68.5 to 66.7 degrees. The
table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d26 | d29 | d35 | d42 | object distance |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.93 | 2.4 | 68.5 | 94.7381 | 16.3473 | 1.9259 | 0.4289 | 521 |
| 2 | 4.32 | 2.5 | 66.7 | 88.5147 | 18.8106 | 1.3606 | 4.7543 | 521 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.3429 | 3.0773 | 1.53158 / 55.08 | asphere |
| 2 | -152.9991 | 4.6204 | air | asphere |
| 3 | 34.7606 | 1.3846 | 1.8919 / 37.13 |  |
| 4 | 19.2195 | 5.4798 | air |  |
| 5 | 36.2946 | 1 | 1.84666 / 23.78 |  |
| 6 | 14.8707 | 6.1153 | air |  |
| 7 | 75.4493 | 0.8457 | 1.58913 / 61.13 |  |
| 8 | 19.6745 | 14.6316 | air |  |
| 9 | -17.325 | 4.2109 | 1.48749 / 70.44 |  |
| 10 | -30.1761 | 1.8922 | air |  |
| 11 | -32.9626 | 5.7247 | 1.744 / 44.79 |  |
| 12 | -28.0063 | 8.9759 | air |  |
| 13 | 1041.4977 | 5.574 | 1.5168 / 64.20 |  |
| 14 | -36.2464 | 0.154 | air |  |
| 15 | 59.3086 | 3.1485 | 1.84666 / 23.78 |  |
| 16 | 128.3643 | 46.8504 | air |  |
| 17 | 35.4296 | 12.1767 | 1.497 / 81.61 |  |
| 18 | -25.6672 | 1.0846 | 1.84666 / 23.78 |  |
| 19 | -35.2205 | 1.6637 | air |  |
| 20 | -43.5278 | 1.0769 | 1.84666 / 23.78 |  |
| 21 | 25.7549 | 11.0101 | 1.497 / 81.61 |  |
| 22 | -41.1762 | 10.3984 | air |  |
| 23 | -50.9712 | 2.8741 | 1.51007 / 56.24 | asphere |
| 24 | -29.2426 | 18.6246 | air | asphere |
| 25 | 61.2034 | 8.3645 | 1.7725 / 49.60 |  |
| 26 | -253.1244 | d26 | air |  |
| 27 | 40.0925 | 1.6538 | 1.84666 / 23.78 |  |
| 28 | 22.2043 | 8.9429 | 1.7495 / 35.28 |  |
| 29 | -334.1461 | d29 | air |  |
| 30 | 44.3763 | 0.7769 | 1.84666 / 23.78 |  |
| 31 | 16.4904 | 5.0825 | 1.56883 / 56.04 |  |
| 32 | -14 | 0.5 | 1.56883 / 56.36 |  |
| 33 | -251.8494 | 1.3927 | air |  |
| 34 | -19.1723 | 1.1869 | 1.84666 / 23.78 |  |
| 35 | -19.5208 | d35 | air |  |
| 36 | infinity | 12.6508 | air | stop |
| 37 | -16.3987 | 3.3462 | 1.651 / 56.16 |  |
| 38 | -8.5 | 0.5 | 1.651 / 56.24 |  |
| 39 | 27.5838 | 5.0683 | 1.497 / 81.61 |  |
| 40 | -30.7966 | 0.45 | air |  |
| 41 | 77.6907 | 6.9708 | 1.497 / 81.61 |  |
| 42 | -24.5845 | d42 | air |  |
| 43 | 53.2978 | 3.2439 | 1.84666 / 23.78 |  |
| 44 | -403.1172 | 11.5376 | air |  |
| 45 | infinity | 23.0769 | 1.7432 / 49.34 | plane plate |
| 46 | infinity | 0.8077 | 1.51633 / 64.14 | plane plate |
| 47 | infinity | 0.0042 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.620293249 | 1.70357594E-03 | 4.05904062E-05 | -1.11878205E-05 | 7.00982088E-07 | -3.68918996E-09 | -1.93515572E-09 | 7.73318916E-11 | 1.91682004E-12 | -1.72744475E-13 | 3.7845296E-16 | 1.84927216E-16 | -2.38528025E-18 | -1.08468875E-19 | 2.07916268E-21 | 3.38211732E-23 | -7.96173114E-25 | -4.42955106E-27 | 1.18510455E-28 |
| 2 | -1.027063063 | 2.31078292E-03 | -1.73028088E-04 | 1.78643738E-05 | -1.16518228E-06 | 4.68145024E-08 | -7.17653489E-10 | -3.85796226E-11 | 1.69631027E-12 | 1.37749504E-14 | -1.16752607E-15 | -1.99558949E-17 | 9.50413282E-19 | 7.02849658E-21 | -2.01105554E-22 | -1.00863053E-23 | 2.18084807E-25 | -4.37341534E-28 | -9.5121837E-30 |
| 23 | -5.65068499 | 5.79605334E-19 | 1.81101355E-04 | -3.48400133E-05 | 2.46761491E-06 | 2.22843484E-07 | -4.03653989E-08 | -4.98833252E-10 | 3.89551888E-10 | -1.34893568E-11 | -1.56884187E-12 | 1.03698414E-13 | 2.28287109E-15 | -3.04447917E-16 | 1.33735506E-18 | 4.10528475E-19 | -6.87546189E-21 | -2.12433728E-22 | 5.07156915E-24 |
| 24 | -0.445682254 | -7.29478021E-19 | 1.92494076E-04 | -2.52977434E-05 | -3.26440369E-07 | 5.4183631E-07 | -3.48248734E-08 | -4.93335359E-09 | 6.49621459E-10 | 4.39237469E-12 | -3.91340769E-12 | 1.18317676E-13 | 9.88608851E-15 | -5.67023604E-16 | -7.53217441E-18 | 1.00921441E-18 | -8.50678823E-21 | -6.43646818E-22 | 1.22441375E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 3.93 | mm | 0.0157 | printed | Table 1 |
| f_2 | focal length (absolute value) | position 2 | 4.32 | mm | 0.0173 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
