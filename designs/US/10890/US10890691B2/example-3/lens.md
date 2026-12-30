# Projection lens with an image inside, 15 elements, 1 mm, f/2.4

- lens: US10890691B2/example-3
- source: US10890691B2
- example: Example 3, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 68.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 15 elements with 4 aspheric surfaces. The
focal length is 1 mm at f/2.4, with a half field of 68.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 79.9876 from surface 1.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 195.7142 | 0.4975 | 1.6779 / 54.89 | asphere |
| 2 | 4.0109 | 1.9993 | air | asphere |
| 3 | 15.4926 | 0.4704 | 1.89286 / 20.36 |  |
| 4 | 3.661 | 2.024 | air |  |
| 5 | -4.3369 | 3.2936 | 1.804 / 46.58 |  |
| 6 | -6.2607 | 0.0939 | air |  |
| 7 | 9.5074 | 1.1141 | 1.801 / 34.97 |  |
| 8 | -29.7013 | 7.1124 | air |  |
| 9 | 41.289 | 0.3764 | 1.84666 / 23.78 |  |
| 10 | 4.655 | 2.7745 | 1.59282 / 68.62 |  |
| 11 | -5.5334 | 3.7706 | air |  |
| 12 | -36.4465 | 1.4119 | 1.58313 / 59.38 | asphere |
| 13 | -6.0679 | 0.0937 | air | asphere |
| 14 | 10.4561 | 2.1548 | 1.53775 / 74.70 |  |
| 15 | -19.5668 | 7.7742 | air |  |
| 16 | -4.6604 | 0.941 | 1.80518 / 25.42 |  |
| 17 | 17.1849 | 3.7392 | 1.68893 / 31.07 |  |
| 18 | -6.1674 | 0.2538 | air |  |
| 19 | 35.5107 | 1.8035 | 1.80518 / 25.42 |  |
| 20 | -16.3231 | 8.7583 | air |  |
| 21 | infinity | 0.941 | air | stop |
| 22 | -5.7953 | 0.3769 | 1.84666 / 23.78 |  |
| 23 | 7.5245 | 0.2447 | air |  |
| 24 | -59.2061 | 1.4003 | 1.59282 / 68.62 |  |
| 25 | -6.1572 | 0.0472 | air |  |
| 26 | 21.6801 | 5.3374 | 1.59282 / 68.62 |  |
| 27 | -5.9345 | 0.0473 | air |  |
| 28 | 8.6732 | 1.3851 | 1.62041 / 60.29 |  |
| 29 | 26.5304 | 1.788 | air |  |
| 30 | infinity | 8.7045 | 1.63854 / 55.38 | plane plate |
| 31 | infinity | 2.6384 | air |  |
| 32 | infinity | 0.5176 | 1.51633 / 64.14 | plane plate |
| 33 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 2.761684492818E-03 | 0 | -6.246578073046E-05 | 0 | 4.140433330214E-07 | 0 | 1.850176020077E-08 | 0 | -1.251500588244E-10 | 0 | -8.19006875584E-12 | 0 | 1.051915766144E-13 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 1.794225357163E-03 | 0 | -2.297701275211E-04 | 0 | 6.390504272154E-05 | 0 | -1.300027385378E-06 | 0 | -3.264024360673E-07 | 0 | 1.420116882346E-08 | 0 | 5.22491895614E-10 | 0 | 0 | 0 | 0 |
| 12 | -2.414363775 | -4.396915068565E-03 | 2.009864308208E-02 | -5.242062773915E-03 | -4.077973441656E-03 | 2.0848284793E-03 | 7.38630025775E-05 | -2.174674833777E-04 | 5.91566861681E-05 | -1.629313322487E-05 | -4.57052231267E-06 | 5.338692400288E-06 | -3.640832533956E-07 | -4.656011846753E-07 | 6.458319004926E-08 | 1.83759093939E-08 | -3.164772063237E-09 | -2.822921924114E-10 | 5.396683695968E-11 |
| 13 | -0.146733433 | -2.101820325099E-03 | 1.476005217856E-02 | 7.396175716689E-03 | -7.521450114392E-03 | -1.231713511214E-03 | 2.389216911711E-03 | -2.585819610699E-04 | -3.468681050614E-04 | 8.951217400914E-05 | 2.330458142127E-05 | -1.009324896771E-05 | -4.706710030318E-07 | 5.584816605192E-07 | -2.462968978601E-08 | -1.530278916891E-08 | 1.442639082346E-09 | 1.652754263186E-10 | -2.087841199729E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (absolute value) |  | 1 | mm | 0.004 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
