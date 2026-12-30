# Projection lens with an image inside, 22 elements, 8.13 mm, f/1.89

- lens: US10788645B2/example-2
- source: US10788645B2
- example: Example 2, in text.md
- type: projection lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.13
- f_number: 1.89
- half_field_deg: 68.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging lens, projection-type
display apparatus, and imaging apparatus". It has 22 elements with 4 aspheric surfaces. The focal
length is 8.13 mm at f/1.89, with a half field of 68.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 9.2 behind surface 33, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -50.0846 | 6.1844 | 1.53158 / 55.08 | asphere |
| 2 | -66277735.5422 | 15.999 | air | asphere |
| 3 | 112.3405 | 2.6071 | 1.80518 / 25.46 |  |
| 4 | 27.3446 | 18.2944 | air |  |
| 5 | 122.1697 | 1.6491 | 1.59282 / 68.62 |  |
| 6 | 34.6524 | 19.3179 | air |  |
| 7 | -32.3275 | 1.451 | 1.497 / 81.61 |  |
| 8 | -1614.6998 | 2.5051 | air |  |
| 9 | -131.9557 | 11.229 | 1.804 / 46.53 |  |
| 10 | -39.0545 | 7.4431 | air |  |
| 11 | -34.9439 | 1.8628 | 1.59282 / 68.62 |  |
| 12 | -117.9694 | 1.0759 | air |  |
| 13 | -293.0357 | 14.6459 | 1.62299 / 58.16 |  |
| 14 | -45.0313 | 2.6111 | air |  |
| 15 | 115.3867 | 5.1235 | 1.92286 / 20.88 |  |
| 16 | 512.3511 | 76.2604 | air |  |
| 17 | 62.4121 | 11.9991 | 1.48749 / 70.24 |  |
| 18 | -89.2805 | 4.6139 | air |  |
| 19 | -284.2455 | 11.0091 | 1.6779 / 55.34 |  |
| 20 | -38.028 | 1.5009 | 1.80518 / 25.46 |  |
| 21 | 34.7907 | 22.509 | 1.497 / 81.61 |  |
| 22 | -55.8399 | 13.0404 | air |  |
| 23 | -54.6938 | 6.799 | 1.58313 / 59.38 | asphere |
| 24 | -41.3244 | 30.5165 | air | asphere |
| 25 | 104.3124 | 10.7991 | 1.80518 / 25.46 |  |
| 26 | -1103.758 | 118.5767 | air |  |
| 27 | 446.7084 | 2.1507 | 1.72151 / 29.23 |  |
| 28 | 58.7486 | 21.02 | 1.5168 / 64.20 |  |
| 29 | -82.5776 | 17.0415 | air |  |
| 30 | 59.5839 | 11.9997 | 1.618 / 63.33 |  |
| 31 | -286.9645 | 18.2421 | air |  |
| 32 | 38.9391 | 3.9112 | 1.68893 / 31.07 |  |
| 33 | 24.0257 | 25.4323 | air |  |
| 34 | -21.1975 | 0.951 | 1.738 / 32.26 |  |
| 35 | 263.2259 | 0.2008 | air |  |
| 36 | 418.6492 | 8.4991 | 1.59282 / 68.62 |  |
| 37 | -30.4689 | 0.199 | air |  |
| 38 | -4993.347 | 14.441 | 1.497 / 81.61 |  |
| 39 | -36.0078 | 23.0191 | air |  |
| 40 | 125.6601 | 6.8 | 1.92286 / 20.88 |  |
| 41 | -217.8092 | 21.269 | air |  |
| 42 | infinity | 42.694 | 1.51633 / 64.14 | plane plate |
| 43 | infinity | 0.3796551 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.55204449 | 1.2607133E-03 | -2.171843E-05 | -2.6234339E-06 | 1.4304636E-07 | -3.6094209E-10 | -1.3242084E-10 | 2.19616E-12 | 5.8097335E-14 | -1.7246111E-15 | -9.5194866E-18 | 6.5726828E-19 | -1.4919729E-21 | -1.3730387E-22 | 8.8585495E-25 | 1.5135518E-26 | -1.3883387E-28 | -6.9100103E-31 | 7.7452078E-33 |
| 2 | 0.500009 | 1.6413539E-03 | -8.2913849E-05 | 3.4114968E-06 | -2.3841913E-07 | 9.315945E-09 | 1.2151485E-10 | -1.424681E-11 | -2.704877E-14 | 1.3788681E-14 | -6.8283528E-17 | -7.0274057E-18 | 3.0306815E-20 | 3.1334947E-21 | -3.3819083E-23 | -1.3614357E-25 | -3.4860213E-27 | 1.3308595E-28 | -8.0139772E-31 |
| 23 | -1.41548632 | 1.0822597E-05 | 1.0361378E-05 | -8.6728832E-07 | 8.1268458E-08 | -1.1806207E-09 | -2.3403049E-10 | 7.484371E-12 | 2.9657866E-13 | -1.2236223E-14 | -2.4785762E-16 | 1.054244E-17 | 1.5819247E-19 | -5.1844898E-21 | -6.8091631E-23 | 1.3987987E-24 | 1.4742009E-26 | -1.6678473E-28 | -9.1136202E-31 |
| 24 | -2.3493368 | -6.643713E-05 | 2.935809E-05 | -3.2849813E-06 | 2.5413547E-07 | -5.3318929E-09 | -6.021017E-10 | 4.8445929E-11 | -8.609775E-13 | -7.2735921E-14 | 4.5626252E-15 | -2.0267024E-17 | -5.9993302E-18 | 1.5211147E-19 | 2.6728572E-21 | -1.4331769E-22 | 4.8164596E-25 | 4.3955491E-26 | -5.1789964E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.13 | mm | 0.0325 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text says that the display side is telecentric. The stop is put where a ray that is
  parallel to the axis there crosses the axis.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
