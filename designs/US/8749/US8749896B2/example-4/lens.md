# Miniature camera lens, 6 elements, 4.352 mm, f/2.43

- lens: US8749896B2/example-4
- source: US8749896B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.352
- f_number: 2.43
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus
provided with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
4.352 mm at f/2.43, with a half field of 38.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.43 (focal length divided by entrance pupil diameter).
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.149 | air | stop |
| 2 | 1.8408 | 0.579 | 1.53391 / 55.89 | element 1, asphere |
| 3 | 5.1626 | 0.262 | air | asphere |
| 4 | 5.5353 | 0.35 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.4568 | 0.101 | air | asphere |
| 6 | 4.1761 | 0.435 | 1.53391 / 55.89 | element 3, asphere |
| 7 | -70.6097 | 0.447 | air | asphere |
| 8 | -2.5854 | 0.4 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.3138 | 0.1 | air | asphere |
| 10 | 4.1331 | 0.4 | 1.63351 / 23.63 | element 5, asphere |
| 11 | 2.0043 | 0.622 | air | asphere |
| 12 | 3.2525 | 0.487 | 1.53391 / 55.89 | element 6, asphere |
| 13 | 1.5122 | 0.7 | air | asphere |
| 14 | infinity | 0.11 | 1.51633 / 64.14 | filter or cover glass |
| 15 | infinity | 0.182 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.2668413 | -1.108165E-02 | 7.807764E-02 | -2.729809E-01 | 5.510127E-01 | -6.083109E-01 | 2.867888E-01 | 4.276434E-02 | -7.294547E-02 |
| 3 | 4.880031 | 5.360216E-03 | -8.973871E-02 | 9.960767E-02 | -1.885297E-01 | 2.402367E-01 | -2.437439E-01 | 1.43226E-01 | -5.176493E-02 |
| 4 | 0.821319 | 1.035119E-02 | -3.501472E-01 | 9.646485E-01 | -2.389931E+00 | 3.341059E+00 | -2.481882E+00 | 7.710986E-01 | -1.919855E-02 |
| 5 | -34.12437 | 6.329889E-02 | -2.233952E-01 | 1.001421E+00 | -2.427533E+00 | 3.030765E+00 | -1.978755E+00 | 5.979893E-01 | -5.368843E-02 |
| 6 | 0.233412 | -1.066528E-02 | -5.441393E-02 | -4.083719E-02 | 2.392734E-01 | -2.825306E-01 | 1.601016E-01 | -3.731292E-02 | 1.121611E-03 |
| 7 | 48.99056 | -9.56222E-02 | 5.96412E-01 | -2.185421E+00 | 4.374096E+00 | -5.257212E+00 | 3.770237E+00 | -1.534264E+00 | 2.932588E-01 |
| 8 | 0.279337 | 5.903202E-02 | 3.651304E-02 | 1.857173E-01 | -3.99042E-01 | 3.651558E-01 | -1.856871E-01 | 3.735904E-02 | -1.247793E-06 |
| 9 | -9.327398 | 9.205111E-02 | -9.153607E-02 | -1.35947E-01 | 3.848871E-01 | -3.917143E-01 | 2.58309E-01 | -1.035826E-01 | 1.719232E-02 |
| 10 | 1.359134 | 1.203716E-01 | -1.331501E-01 | -2.094695E-02 | 2.166225E-02 | -2.097401E-03 | 1.911541E-03 | 4.830337E-04 | -5.48026E-04 |
| 11 | -26.75796 | 2.135379E-02 | 1.084881E-02 | -5.95738E-02 | 2.070296E-03 | 1.354762E-02 | -1.360788E-03 | -9.113309E-04 | 1.18439E-04 |
| 12 | -4.323339 | 4.06942E-03 | -4.2986E-01 | 2.540773E-01 | -2.945759E-03 | -3.775477E-02 | 1.644838E-02 | -3.837611E-03 | 4.017754E-04 |
| 13 | -6.70921 | 1.040346E-02 | -2.101264E-01 | 1.452507E-01 | -3.473247E-02 | -1.020431E-03 | 2.846232E-03 | -9.146502E-04 | 1.128361E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.352 | mm | 0.0174 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
