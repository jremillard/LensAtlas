# Projection lens with an image inside, 22 elements, 8.16 mm, f/1.89

- lens: US10788645B2/example-3
- source: US10788645B2
- example: Example 3, in text.md
- type: projection lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.16
- f_number: 1.89
- half_field_deg: 68.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging lens, projection-type
display apparatus, and imaging apparatus". It has 22 elements with 4 aspheric surfaces. The focal
length is 8.16 mm at f/1.89, with a half field of 68.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 7.1 behind surface 33, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -49.352 | 6.2009 | 1.53158 / 55.08 | asphere |
| 2 | -589.3033 | 15.9991 | air | asphere |
| 3 | 147.1289 | 2.599 | 1.80518 / 25.46 |  |
| 4 | 38.0779 | 16.5008 | air |  |
| 5 | 216.0961 | 1.65 | 1.59282 / 68.62 |  |
| 6 | 28.4646 | 21.5487 | air |  |
| 7 | -34.77 | 1.4508 | 1.497 / 81.61 |  |
| 8 | -598.8344 | 1.7823 | air |  |
| 9 | -145.0858 | 10.9998 | 1.7725 / 49.60 |  |
| 10 | -40.275 | 8.2014 | air |  |
| 11 | -34.178 | 1.7801 | 1.59282 / 68.62 |  |
| 12 | -109.9796 | 1.044 | air |  |
| 13 | -330.1369 | 14.5008 | 1.62299 / 58.16 |  |
| 14 | -45.3179 | 12.386 | air |  |
| 15 | 121.3891 | 4.9991 | 1.92286 / 20.88 |  |
| 16 | 704.1801 | 66.0941 | air |  |
| 17 | 65.2561 | 15.0069 | 1.48749 / 70.24 |  |
| 18 | -82.8908 | 4.5535 | air |  |
| 19 | -261.2348 | 10.509 | 1.6516 / 58.55 |  |
| 20 | -37.9935 | 1.4991 | 1.80518 / 25.46 |  |
| 21 | 34.727 | 22.5091 | 1.497 / 81.61 |  |
| 22 | -50.6759 | 12.9627 | air |  |
| 23 | -52.0756 | 6.7991 | 1.58313 / 59.38 | asphere |
| 24 | -39.5285 | 25.8325 | air | asphere |
| 25 | 112.7138 | 11.9991 | 1.80518 / 25.46 |  |
| 26 | -441.133 | 129.5346 | air |  |
| 27 | -1232.2797 | 2.15 | 1.72047 / 34.71 |  |
| 28 | 59.9312 | 20.8191 | 1.5168 / 64.20 |  |
| 29 | -85.4862 | 0.9991 | air |  |
| 30 | 65.1706 | 13.0012 | 1.618 / 63.33 |  |
| 31 | -229.6473 | 27.2802 | air |  |
| 32 | 38.0523 | 4.6305 | 1.71736 / 29.52 |  |
| 33 | 24.5564 | 26.5675 | air |  |
| 34 | -21.0534 | 0.9491 | 1.738 / 32.26 |  |
| 35 | 695.5711 | 0.4991 | air |  |
| 36 | -509.1829 | 8.4996 | 1.59282 / 68.62 |  |
| 37 | -30.6166 | 0.1993 | air |  |
| 38 | 824.6118 | 10.7991 | 1.497 / 81.61 |  |
| 39 | -34.9526 | 25.0879 | air |  |
| 40 | 200.0595 | 6.7991 | 1.92286 / 20.88 |  |
| 41 | -154.1413 | 21.269 | air |  |
| 42 | infinity | 42.694 | 1.51633 / 64.14 | plane plate |
| 43 | infinity | 5.417577 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.58999095 | 1.0024299E-03 | -1.5024146E-05 | -1.9167614E-06 | 1.0203374E-07 | -4.2568831E-10 | -8.4148099E-11 | 1.5475494E-12 | 3.1519899E-14 | -1.0719992E-15 | -3.2832655E-18 | 3.6711736E-19 | -1.3712002E-21 | -6.9189687E-23 | 5.2031897E-25 | 6.88436E-27 | -6.9413262E-29 | -2.8342047E-31 | 3.4280103E-33 |
| 2 | 0.4999954 | 1.2605711E-03 | -5.3045762E-05 | 9.589639E-07 | -4.4276228E-08 | 2.8806096E-09 | -1.3460921E-11 | -3.1847352E-12 | 3.4902474E-14 | 2.115293E-15 | -3.0362462E-17 | -7.4949034E-19 | 1.0889694E-20 | 2.0437725E-22 | -3.3116307E-24 | -1.0544676E-26 | 1.3689396E-28 | 3.1777434E-30 | -2.5212082E-32 |
| 23 | -2.0295965 | -6.0237058E-06 | 1.2980808E-05 | -1.1048679E-06 | 9.0087625E-08 | -1.7688263E-09 | -2.6678792E-10 | 1.2121146E-11 | 2.5522414E-13 | -2.1571165E-14 | -1.2498451E-17 | 1.923357E-17 | -1.6956894E-19 | -9.1019012E-21 | 1.5112413E-22 | 2.1314245E-24 | -5.9102745E-26 | -1.9015014E-28 | 9.2181084E-30 |
| 24 | -1.23403084 | -7.5963198E-05 | 3.5041616E-05 | -3.7737154E-06 | 2.8065918E-07 | -3.6723686E-09 | -9.3326498E-10 | 5.4743621E-11 | 2.2639224E-13 | -1.201217E-13 | 3.0623695E-15 | 9.3072831E-17 | -5.5557182E-18 | 1.8553936E-20 | 3.7494435E-21 | -6.467935E-23 | -6.7845507E-25 | 2.5450917E-26 | -1.6529642E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.16 | mm | 0.0326 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text says that the display side is telecentric. The stop is put where a ray that is
  parallel to the axis there crosses the axis.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
