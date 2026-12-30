# Miniature camera lens, 7 elements, 6.332 mm, f/1.89

- lens: US12242034B2/table-5
- source: US12242034B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.332
- f_number: 1.89
- half_field_deg: 42.65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens
system". It has 7 elements and 14 aspheric surfaces. The focal length is 6.332 mm at f/1.89, with a
half field of 42.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- F-number 1.89 (focal length divided by entrance pupil diameter).
- Half field: 42.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.399 | 0.871 | 1.546 / 55.990 | element 1, asphere |
| 2 | 12.536 | 0.074 | air | asphere |
| 3 | 17.655 | 0.27 | 1.679 / 19.238 | element 2, asphere |
| 4 | 6.136 | 0.381 | air | asphere |
| 5 | -36.792 | 0.394 | 1.571 / 37.403 | element 3, asphere |
| 6 | -11.758 | 0.182 | air | asphere |
| 7 | 45.116 | 0.329 | 1.657 / 21.536 | element 4, asphere |
| 8 | 17.224 | 0.676 | air | asphere |
| 9 | 9.174 | 0.395 | 1.571 / 37.403 | element 5, asphere |
| 10 | 7.179 | 0.407 | air | asphere |
| 11 | 3.771 | 0.591 | 1.546 / 55.990 | element 6, asphere |
| 12 | 15.106 | 0.914 | air | asphere |
| 13 | 28.819 | 0.47 | 1.537 / 55.735 | element 7, asphere |
| 14 | 2.640 | 0.208 | air | asphere |
| 15 | infinity | 0.11 | 1.519 / 64.197 | filter or cover glass |
| 16 | infinity | 0.835 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.805679 | 9.28E-03 | -1.2159E-02 | 5.116E-03 | 1.04189E-01 | -3.54181E-01 | 5.98976E-01 | -6.34794E-01 | 4.53992E-01 | -2.25453E-01 | 7.8048E-02 | -1.8505E-02 | 2.867E-03 | -2.62E-04 | 1.1E-05 |
| 2 | -32.874432 | 1.3765E-02 | -1.77093E-01 | 8.59671E-01 | -2.504346E+00 | 4.878402E+00 | -6.657398E+00 | 6.520376E+00 | -4.635296E+00 | 2.39284E+00 | -8.86995E-01 | 2.29857E-01 | -3.9501E-02 | 4.042E-03 | -1.86E-04 |
| 3 | 96.80306 | -2.1121E-02 | 1.37314E-01 | -7.10111E-01 | 2.541644E+00 | -6.098058E+00 | 1.011107E+01 | -1.188598E+01 | 1.0049932E+01 | -6.130769E+00 | 2.673472E+00 | -8.12465E-01 | 1.63386E-01 | -1.9535E-02 | 1.051E-03 |
| 4 | 9.752771 | 3.4144E-02 | -3.94268E-01 | 2.462964E+00 | -9.391366E+00 | 2.3828854E+01 | -4.2008139E+01 | 5.2709979E+01 | -4.7597287E+01 | 3.0924684E+01 | -1.4277291E+01 | 4.550588E+00 | -9.46899E-01 | 1.14961E-01 | -6.118E-03 |
| 5 | 0 | -4.956E-03 | -1.20828E-01 | 1.138476E+00 | -5.64435E+00 | 1.7354874E+01 | -3.5489539E+01 | 5.01871E+01 | -5.0099391E+01 | 3.5527948E+01 | -1.7761485E+01 | 6.105153E+00 | -1.369204E+00 | 1.79717E-01 | -1.042E-02 |
| 6 | 63.457108 | -2.5771E-02 | -1.4832E-02 | 2.47133E-01 | -9.92443E-01 | 2.655019E+00 | -5.216149E+00 | 7.627532E+00 | -8.233488E+00 | 6.465091E+00 | -3.618789E+00 | 1.399324E+00 | -3.53909E-01 | 5.2537E-02 | -3.464E-03 |
| 7 | 0 | 1.909E-02 | -1.052001E+00 | 6.539123E+00 | -2.4610225E+01 | 6.1691144E+01 | -1.0773827E+02 | 1.34458892E+02 | -1.214435E+02 | 7.9507179E+01 | -3.7342095E+01 | 1.2257402E+01 | -2.668917E+00 | 3.46301E-01 | -2.027E-02 |
| 8 | -99 | -7.8025E-02 | 2.01999E-01 | -1.07751E+00 | 3.813858E+00 | -8.822656E+00 | 1.3904621E+01 | -1.5399332E+01 | 1.2192334E+01 | -6.933978E+00 | 2.809754E+00 | -7.915E-01 | 1.47258E-01 | -1.6263E-02 | 8.07E-04 |
| 9 | 10.375263 | -4.4643E-02 | -3.0067E-02 | 1.25109E-01 | -2.21418E-01 | 2.72391E-01 | -2.45478E-01 | 1.62485E-01 | -7.8698E-02 | 2.7651E-02 | -6.931E-03 | 1.203E-03 | -1.37E-04 | 9E-06 | 0 |
| 10 | 3.599462 | -6.3121E-02 | -2.5756E-02 | 7.2335E-02 | -7.1941E-02 | 4.7726E-02 | -2.2951E-02 | 8.147E-03 | -2.139E-03 | 4.12E-04 | -5.7E-05 | 6E-06 | 0 | 0 | 0 |
| 11 | -7.888093 | 3.1208E-02 | -7.2711E-02 | 6.3772E-02 | -4.2397E-02 | 2.1092E-02 | -7.78E-03 | 2.101E-03 | -4.1E-04 | 5.7E-05 | -6E-06 | 0 | 0 | 0 | 0 |
| 12 | 15.47192 | 6.3348E-02 | -6.1262E-02 | 3.6716E-02 | -1.6865E-02 | 5.889E-03 | -1.564E-03 | 3.16E-04 | -4.8E-05 | 5E-06 | 0 | 0 | 0 | 0 | 0 |
| 13 | -43.360409 | -5.8991E-02 | -7.783E-03 | 1.8137E-02 | -8.645E-03 | 2.469E-03 | -4.87E-04 | 6.9E-05 | -7E-06 | 1E-06 | 0 | 0 | 0 | 0 | 0 |
| 14 | -2.534181 | -7.2255E-02 | 1.4291E-02 | 4.45E-04 | -1.086E-03 | 3.23E-04 | -5.5E-05 | 6E-06 | -1E-06 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.332 | mm | 0.0253 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 1.6 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- The text only says that the stop is between the second and the third lens, as an example. Surface
  5 is our choice.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
