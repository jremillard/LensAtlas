# Miniature camera lens, 7 elements, 6.637 mm, f/1.48

- lens: US11947080B2/embodiment-2
- source: US11947080B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.637
- f_number: 1.48
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou Raytech Optronics Co., Ltd. from the patent "Camera optical
lens". It has 7 elements and 14 aspheric surfaces. The focal length is 6.637 mm at f/1.48, with a
half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.867 | air | stop in the patent, stop |
| 2 | 3.223 | 1.101 | 1.5357 / 74.64 | 1 in the patent, element 1, asphere |
| 3 | 12.627 | 0.162 | air | 2 in the patent, asphere |
| 4 | 7.014 | 0.3 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 5.494 | 0.853 | air | 4 in the patent, asphere |
| 6 | 18.849 | 0.284 | 1.67 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 8.663 | 0.048 | air | 6 in the patent, asphere |
| 8 | 19.773 | 0.845 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -7.4 | 0.809 | air | 8 in the patent, asphere |
| 10 | 19.388 | 0.625 | 1.64 / 23.54 | 9 in the patent, element 5, asphere |
| 11 | 19.146 | 0.321 | air | 10 in the patent, asphere |
| 12 | 8.276 | 0.727 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | 54.622 | 0.88 | air | 12 in the patent, asphere |
| 14 | -8.55 | 0.734 | 1.5444 / 55.82 | 13 in the patent, element 7, asphere |
| 15 | 4.093 | 0.349 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.161 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.3413 | -1.4291E-03 | -3.5011E-04 | 9.2096E-05 | -4.7313E-05 | 5.0159E-06 | 1.7299E-06 | -8.3867E-07 |
| 3 | -14.182 | -4.6115E-03 | 2.1564E-03 | -6.0744E-04 | 1.0182E-04 | -4.0139E-06 | -3.5223E-06 | 9.1473E-07 |
| 4 | 8.8577 | -1.1844E-02 | 4.1861E-03 | -1.5571E-03 | 9.1151E-04 | -5.2813E-04 | 2.0623E-04 | -4.8863E-05 |
| 5 | 5.9087 | -8.0343E-03 | 2.029E-03 | -2.3256E-05 | -4.3353E-04 | 3.0933E-04 | -1.3626E-04 | 3.7735E-05 |
| 6 | -200 | -2.7181E-02 | 5.5424E-03 | -1.0634E-02 | 9.2379E-03 | -5.445E-03 | 2.1507E-03 | -5.3332E-04 |
| 7 | -148.6 | -1.183E-02 | -1.4889E-04 | -8.1569E-03 | 7.1279E-03 | -3.2541E-03 | 9.4181E-04 | -1.7551E-04 |
| 8 | 73.818 | -2.0255E-02 | 2.2004E-02 | -2.3319E-02 | 1.5874E-02 | -6.7138E-03 | 1.7868E-03 | -2.9377E-04 |
| 9 | -43.987 | -2.3749E-02 | 1.5886E-03 | 3.0727E-03 | -2.9567E-03 | 1.5748E-03 | -5.127E-04 | 9.9336E-05 |
| 10 | -85.566 | -3.2628E-03 | -5.3101E-03 | 6.7635E-04 | 3.6361E-04 | -2.1343E-04 | 4.5665E-05 | -4.1917E-06 |
| 11 | 5.8277 | 2.8003E-03 | -8.1346E-03 | 1.4653E-03 | 2.3406E-04 | -1.8488E-04 | 4.3861E-05 | -5.4155E-06 |
| 12 | -2.0332 | -3.5426E-03 | -4.2355E-03 | 1.6042E-04 | 1.9571E-04 | -4.0228E-05 | 9.7959E-07 | 5.5921E-07 |
| 13 | 72.671 | -5.137E-03 | -4.2869E-04 | -7.3107E-04 | 2.9888E-04 | -4.9782E-05 | 4.3964E-06 | -2.126E-07 |
| 14 | 1.79 | -4.0009E-02 | 8.8532E-03 | -1.632E-03 | 2.4175E-04 | -2.3144E-05 | 1.3665E-06 | -4.8483E-08 |
| 15 | -11.774 | -1.6752E-02 | 3.2861E-03 | -4.3245E-04 | 3.9314E-05 | -2.5018E-06 | 1.088E-07 | -3.0858E-09 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.2765E-07 | -7.8141E-09 |
| 3 | -9.1461E-08 | 2.7365E-09 |
| 4 | 6.3902E-06 | -3.5332E-07 |
| 5 | -6.0703E-06 | 4.3027E-07 |
| 6 | 7.496E-05 | -4.5324E-06 |
| 7 | 1.9706E-05 | -1.0151E-06 |
| 8 | 2.7385E-05 | -1.1094E-06 |
| 9 | -1.0603E-05 | 4.8417E-07 |
| 10 | 3.2308E-08 | 1.224E-08 |
| 11 | 3.4696E-07 | -9.0494E-09 |
| 12 | -7.0779E-08 | 2.6883E-09 |
| 13 | 5.2073E-09 | -4.8656E-11 |
| 14 | 9.5299E-10 | -8.0041E-12 |
| 15 | 5.1364E-11 | -3.7758E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.637 | mm | 0.0265 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.0 deg | 6.129 | mm | 0.123 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 5.89912): model chief ray fails near 40 deg; extrapolated
  about 5.9-6.0 against printed IH 6.129 (sensor value); coefficients match TABLE 6.
