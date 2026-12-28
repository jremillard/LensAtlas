# Miniature camera lens, 7 elements, 4.22 mm, f/1.8

- lens: US10838173B2/embodiment-6
- source: US10838173B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.22
- f_number: 1.8
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
imaging apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 4.22 mm at f/1.8, with a half field of 39.3 degrees.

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
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.362 | air | stop |
| 2 | 2.169 | 0.533 | 1.545 / 56 | element 1, asphere |
| 3 | 19.514 | 0.04 | air | asphere |
| 4 | 2.061 | 0.23 | 1.648 / 22 | element 2, asphere |
| 5 | 1.486 | 0.395 | air | asphere |
| 6 | infinity | 0.104 | air |  |
| 7 | -48.674 | 0.24 | 1.544 / 56 | element 3, asphere |
| 8 | 25.203 | 0.055 | air | asphere |
| 9 | 7.925 | 0.891 | 1.544 / 56 | element 4, asphere |
| 10 | -3.584 | 0.132 | air | asphere |
| 11 | -1.341 | 0.413 | 1.664 / 20.5 | element 5, asphere |
| 12 | -2.198 | 0.04 | air | asphere |
| 13 | 1.455 | 0.36 | 1.544 / 56 | element 6, asphere |
| 14 | 2.366 | 0.638 | air | asphere |
| 15 | 1.99 | 0.375 | 1.552 / 49.3 | element 7, asphere |
| 16 | 1.185 | 0.5 | air | asphere |
| 17 | infinity | 0.285 | 1.517 / 64.2 |  |
| 18 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.14554 | 1.0181E-02 | -1.3817E-02 | 3.7921E-02 | -5.0104E-02 | 3.4299E-02 | -9.3457E-03 | 0 |
| 3 | 90 | -4.7692E-02 | 1.7031E-01 | -2.5741E-01 | 2.0932E-01 | -8.6158E-02 | 1.2736E-02 | 0 |
| 4 | -8.6339 | -4.2445E-02 | 1.4381E-01 | -2.3485E-01 | 2.028E-01 | -9.0999E-02 | 1.5341E-02 | 0 |
| 5 | -3.4993 | -7.4627E-03 | 3.4565E-02 | -8.0279E-03 | -2.2941E-02 | 2.4988E-02 | -7.4871E-03 | 0 |
| 7 | 90 | -6.1162E-02 | 2.625E-02 | -1.765E-02 | 3.494E-02 | -3.1021E-02 | 8.7361E-03 | 0 |
| 8 | 90 | -2.3871E-01 | 1.1276E-01 | 1.9325E-01 | -2.5755E-01 | 1.2415E-01 | -2.2621E-02 | 0 |
| 9 | -90 | -1.9026E-01 | 4.2644E-02 | 2.512E-01 | -2.948E-01 | 1.3288E-01 | -2.1864E-02 | 0 |
| 10 | 2.8995 | -2.2136E-02 | -1.6201E-01 | 2.5026E-01 | -1.6012E-01 | 4.7111E-02 | -5.1196E-03 | 0 |
| 11 | -7.2594 | -1.2156E-01 | 2.3305E-02 | 1.212E-01 | -1.4095E-01 | 7.3124E-02 | -1.8365E-02 | 1.7933E-03 |
| 12 | -0.33328 | -6.4901E-02 | 1.3013E-01 | -8.9939E-02 | 2.9761E-02 | -1.5833E-03 | -1.1174E-03 | 1.6626E-04 |
| 13 | -8.2304 | 8.5537E-02 | -7.6512E-02 | 1.7353E-02 | -7.6782E-04 | -8.1392E-04 | 2.3978E-04 | -2.0131E-05 |
| 14 | -1.8355 | 6.3905E-02 | -7.8717E-02 | 2.9315E-02 | -6.3269E-03 | 8.4647E-04 | -6.4951E-05 | 2.1177E-06 |
| 15 | -14.767 | -1.5883E-01 | 4.1388E-02 | -1.1451E-03 | -1.1595E-03 | 2.204E-04 | -1.6674E-05 | 4.7233E-07 |
| 16 | -5.3551 | -1.1418E-01 | 4.2549E-02 | -1.1189E-02 | 1.8503E-03 | -1.7453E-04 | 8.699E-06 | -1.8192E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.0169 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.43 | mm | 0.0354 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.75 | mm | 0.078 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -30.49 | mm | 0.244 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.66 | mm | 0.0373 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.42 | mm | 0.0514 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.1 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -6.36 | mm | 0.0509 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
