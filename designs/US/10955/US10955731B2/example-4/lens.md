# Projection zoom lens with an image inside, 23 elements, 1 to 1.1 mm, f/2.4 to 2.51

- lens: US10955731B2/example-4
- source: US10955731B2
- example: Example 4, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.1
- f_number: 2.4 to 2.51
- half_field_deg: 68.5 to 66.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 23 elements with 4 aspheric surfaces. The
focal length is 1 to 1.1 mm at f/2.4 to 2.51, with a half field of 68.5 to 66.7 degrees. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 35.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d26 | d29 | d34 | d40 | object distance |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.4 | 68.5 | 24.2926 | 4.1887 | 0.6458 | 0.0724 | 151 |
| 2 | 1.1 | 2.51 | 66.7 | 22.7793 | 4.8168 | 0.3625 | 1.2409 | 151 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.2359 | 0.8486 | 1.53158 / 55.08 | asphere |
| 2 | -28.2241 | 1.1732 | air | asphere |
| 3 | 8.6363 | 0.3519 | 1.8919 / 37.13 |  |
| 4 | 4.8875 | 1.3519 | air |  |
| 5 | 8.7563 | 0.2542 | 1.84666 / 23.78 |  |
| 6 | 3.7666 | 1.6261 | air |  |
| 7 | 27.1732 | 0.215 | 1.62041 / 60.29 |  |
| 8 | 4.8844 | 3.7608 | air |  |
| 9 | -4.3942 | 1.0672 | 1.48749 / 70.44 |  |
| 10 | -7.7489 | 0.4679 | air |  |
| 11 | -8.2994 | 1.4574 | 1.7725 / 49.60 |  |
| 12 | -7.2011 | 2.2771 | air |  |
| 13 | 446.1962 | 1.3573 | 1.53996 / 59.46 |  |
| 14 | -9.3869 | 0.29 | air |  |
| 15 | 14.9691 | 0.5872 | 1.84666 / 23.78 |  |
| 16 | 32.7596 | 11.7608 | air |  |
| 17 | 9.1455 | 3.1607 | 1.497 / 81.61 |  |
| 18 | -6.493 | 0.2757 | 1.84666 / 23.78 |  |
| 19 | -8.9219 | 0.4432 | air |  |
| 20 | -11.2173 | 0.2737 | 1.84666 / 23.78 |  |
| 21 | 6.4125 | 2.866 | 1.497 / 81.61 |  |
| 22 | -10.2691 | 2.9067 | air |  |
| 23 | -12.6928 | 0.7289 | 1.51007 / 56.24 | asphere |
| 24 | -7.4063 | 4.888 | air | asphere |
| 25 | 15.7427 | 2.0255 | 1.7725 / 49.60 |  |
| 26 | -63.6096 | d26 | air |  |
| 27 | 10.2332 | 0.4204 | 1.84666 / 23.78 |  |
| 28 | 5.5256 | 1.6492 | 1.7495 / 35.28 |  |
| 29 | -62.6221 | d29 | air |  |
| 30 | 10.5774 | 0.1955 | 1.84666 / 23.78 |  |
| 31 | 4.1526 | 0.798 | 1.51823 / 58.90 |  |
| 32 | -67.8958 | 0.4102 | air |  |
| 33 | -4.8371 | 0.458 | 1.58913 / 61.13 |  |
| 34 | -4.9465 | d34 | air |  |
| 35 | infinity | 3.9364 | air | stop |
| 36 | -4.0669 | 0.1975 | 1.62041 / 60.29 |  |
| 37 | 6.7511 | 1.3081 | 1.497 / 81.61 |  |
| 38 | -7.6316 | 0.149 | air |  |
| 39 | 26.1405 | 1.6069 | 1.497 / 81.61 |  |
| 40 | -5.872 | d40 | air |  |
| 41 | 14.9937 | 0.8491 | 1.84666 / 23.78 |  |
| 42 | -43.649 | 2.8269 | air |  |
| 43 | infinity | 5.8658 | 1.7432 / 49.34 | plane plate |
| 44 | infinity | 0.2053 | 1.51633 / 64.14 | plane plate |
| 45 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.596892783 | 2.94096605E-02 | 2.54314952E-03 | -2.99093675E-03 | 6.90203693E-04 | -2.75622057E-06 | -3.03379197E-05 | 4.32859625E-06 | 4.93579158E-07 | -1.57177494E-07 | 6.0171164E-10 | 2.67116714E-09 | -1.29189951E-10 | -2.47313806E-11 | 1.83026221E-12 | 1.21478425E-13 | -1.11469981E-14 | -2.50421544E-16 | 2.6238491E-17 |
| 2 | -2.95896304 | 3.94646509E-02 | -9.89086482E-03 | 4.09481963E-03 | -1.21561661E-03 | 1.94759505E-04 | -8.62176632E-06 | -2.57358698E-06 | 3.61666513E-07 | 1.52636607E-08 | -3.83523428E-09 | -3.12298347E-10 | 5.22161852E-11 | 1.69771022E-12 | -1.67572897E-13 | -3.75983735E-14 | 3.16409257E-15 | -2.55888051E-17 | -2.14529058E-18 |
| 23 | -5.76816872 | -2.82131063E-17 | 1.74094669E-03 | -3.58482466E-03 | 3.8130634E-03 | -5.82333466E-04 | -6.11459156E-04 | 1.53749482E-04 | 7.82158145E-05 | -2.76661632E-05 | -4.15138861E-06 | 2.34864643E-06 | 2.36691118E-08 | -9.8489961E-08 | 5.39474271E-09 | 2.02156259E-09 | -1.83699968E-10 | -1.63045515E-11 | 1.85130929E-12 |
| 24 | -0.569977131 | -3.12244935E-17 | 4.46947708E-03 | -4.73744684E-03 | 2.94648417E-03 | 6.33671754E-04 | -8.98804578E-04 | 2.41996323E-05 | 1.40479541E-04 | -2.38947838E-05 | -9.73823293E-06 | 2.74866904E-06 | 2.62258605E-07 | -1.35268198E-07 | 1.34869421E-09 | 3.10562024E-09 | -1.89593945E-10 | -2.7337308E-11 | 2.47453151E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 1 | mm | 0.004 | printed | Table 13 |
| f_2 | focal length (absolute value) | position 2 | 1.1 | mm | 0.0044 | printed | Table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- Two flat mirrors fold the light. They are left out here and the path is drawn straight: the
  thickness of surface 16 is the sum 6.6295 + 5.1313, that of surface 26 the sum 10.4431 + DD[26] of
  the zoom table.
- The table was read by an AI from the text of the patent and traced before it was taken.
