# Miniature camera lens, 6 elements, 6.544 mm, f/1.6

- lens: US10139590B2/example-7
- source: US10139590B2
- example: Example 7, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.544
- f_number: 1.6
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging
apparatus". It has 6 elements and 8 aspheric surfaces. The focal length is 6.544 mm at f/1.6, with a
half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.25375 | 0.84 | 1.58913 / 61.13 | element 1 |
| 2 | 5.41263 | 1.55 | air |  |
| 3 | infinity | 3.034 | 1.53156 / 55.12 | element 2, asphere |
| 4 | -7.13249 | 1.402 | air | asphere |
| 5 | infinity | 0.336 | air | stop |
| 6 | 10.34211 | 3.4 | 1.755 / 52.32 | element 3 |
| 7 | -10.30211 | 0.281 | air |  |
| 8 | 15.90013 | 0.933 | 1.6336 / 23.61 | element 4, asphere |
| 9 | 4.38936 | 1 | air | asphere |
| 10 | 8.9512 | 3.234 | 1.53156 / 55.12 | element 5, asphere |
| 11 | -8.15072 | 0.393 | air | asphere |
| 12 | -193.72976 | 1.948 | 1.6336 / 23.61 | element 6, asphere |
| 13 | 9.98584 | 0.3 | air | asphere |
| 14 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.957 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -9.4248005E-04 | -1.3408173E-03 | 1.4605185E-03 | -5.0789806E-04 | -1.3214264E-04 | 1.2818292E-04 |
| 4 | -4.3442831 | -1.9485093E-19 | -1.9334993E-03 | -1.8204178E-04 | -8.3738261E-06 | 7.8766054E-05 | -1.0559127E-05 | -6.8575916E-06 |
| 8 | -5.9877727 | 1.5162084E-18 | -8.7473058E-03 | -1.1118407E-03 | 1.3171626E-03 | -1.2855224E-04 | -3.0038134E-05 | 3.3843451E-05 |
| 9 | -0.19698429 | -6.1379449E-19 | -1.1093043E-02 | -2.1839606E-03 | 1.8956476E-03 | 4.1392467E-04 | -4.8333158E-04 | 1.6115353E-05 |
| 10 | 0.1694738 | 7.528457E-18 | 2.8755291E-03 | 9.91038E-04 | -3.956774E-03 | 2.6395809E-03 | 4.7507419E-05 | -6.8823865E-04 |
| 11 | -5.8177726 | 1.668254E-18 | 3.6719046E-03 | -3.0988439E-04 | -1.0944062E-03 | 1.5193198E-04 | 1.5263605E-04 | -1.1853238E-05 |
| 12 | 0.6217576 | 0 | -2.7136385E-03 | 1.5457626E-03 | -3.2230646E-03 | 9.78655E-04 | 3.1319524E-04 | -2.5199091E-04 |
| 13 | -1.48625921 | 5.5781354E-19 | -2.7204546E-03 | -1.7192082E-03 | 1.0721644E-03 | -3.6057869E-04 | -3.593741E-05 | 9.7647934E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -1.0813382E-05 | -1.0276394E-05 | 1.9419087E-06 | 3.5989264E-07 | -9.3558896E-08 | -4.6786019E-09 | 1.57209E-09 |
| 4 | 1.4168443E-06 | 2.4618983E-07 | -6.1382387E-08 | -3.7044375E-09 | 1.1719841E-09 | 1.7132468E-11 | -9.1971462E-12 |
| 8 | -1.1500216E-05 | -2.2882798E-06 | 1.1306288E-06 | 8.6712675E-08 | -4.5987116E-08 | -1.4157776E-09 | 7.0575194E-10 |
| 9 | 9.0185015E-05 | -1.7910024E-05 | -7.0803925E-06 | 1.7412286E-06 | 2.5391064E-07 | -5.8527889E-08 | -1.8089283E-09 |
| 10 | 1.8547075E-04 | 4.9994684E-05 | -2.2948286E-05 | -1.3849393E-06 | 1.1601673E-06 | -5.6169536E-09 | -1.9463837E-08 |
| 11 | -1.1332813E-05 | 4.6153077E-07 | 4.6114378E-07 | -9.2506034E-09 | -9.6912519E-09 | 7.5129298E-11 | 8.2510123E-11 |
| 12 | 3.0082405E-05 | 2.2270456E-05 | -6.6987925E-06 | -8.6591207E-07 | 4.0890731E-07 | 1.2782284E-08 | -8.6474326E-09 |
| 13 | -2.2083153E-05 | -4.4726772E-06 | 1.5886012E-06 | 1.381721E-07 | -5.7913737E-08 | -1.6340606E-09 | 8.044351E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.544 | mm | 0.0262 | printed | TABLE-US-00019 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.85 | mm | 0.0154 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
