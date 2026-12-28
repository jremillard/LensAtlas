# Miniature camera lens, 5 elements, 4.15 mm, f/2.7

- lens: US8514500B2/embodiment-1
- source: US8514500B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.15
- f_number: 2.7
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system". It has
5 elements and 10 aspheric surfaces. The focal length is 4.15 mm at f/2.7, with a half field of 34
degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.55802 | 0.657 | 1.544 / 55.9 | element 1, asphere |
| 3 | -10.1048 | 0.05 | air | asphere |
| 4 | 44.374 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.1127 | 0.777 | air | asphere |
| 6 | -0.72748 | 0.354 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.79521 | 0.05 | air | asphere |
| 8 | 2.01288 | 0.561 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.44328 | 0.235 | air | asphere |
| 10 | 43.0293 | 0.789 | 1.535 / 56.3 | element 5, asphere |
| 11 | -32.041 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.506 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.11471 | 1.75183E-03 | 1.21681E-02 | -1.01806E-01 | -1.84186E-01 | 3.50045E-01 | -5.24312E-02 | -3.39505E-01 |
| 3 | -44.0057 | -1.35597E-01 | -4.30252E-02 | -6.17697E-02 | -1.57537E-04 | 9.32697E-02 | 7.25932E-02 | -2.14505E-01 |
| 4 | 3 | 1.3525E-02 | -1.3243E-02 | -3.78488E-02 | -3.82448E-02 | 3.09394E-01 | -5.96524E-02 | -1.66406E-01 |
| 5 | 0.376521 | 1.35557E-01 | 1.66766E-02 | 5.13951E-02 | -1.43386E-01 | 8.95556E-02 | 3.46529E-01 | -3.21664E-01 |
| 6 | -2.93935 | -4.40073E-01 | 3.40186E-01 | 7.01881E-02 | -7.33176E-02 | -3.23799E-01 | 7.35538E-01 | -5.74162E-01 |
| 7 | -1.35932 | -5.68647E-02 | -7.61929E-03 | 9.51652E-02 | 6.79761E-02 | -4.52519E-02 | -4.81091E-02 | 2.39212E-02 |
| 8 | -18.8258 | -7.91429E-02 | 3.16688E-02 | -1.14709E-02 | 1.22331E-03 | 1.95615E-04 | -3.3995E-05 | 0 |
| 9 | -9.16674 | -5.28179E-02 | 1.69575E-02 | -5.4901E-03 | 7.47204E-04 | -2.55977E-06 | -8.68525E-06 | 0 |
| 10 | -70 | 2.22995E-04 | -4.68155E-05 | 1.66093E-04 | 3.85292E-06 | -7.37754E-06 | 0 | 0 |
| 11 | -70 | -2.37072E-02 | 4.25393E-03 | -3.55965E-05 | -2.58126E-05 | -2.41495E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.15 | mm | 0.0166 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.53 | mm | 0.0202 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.24 | mm | 0.0419 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 18.65 | mm | 0.149 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.36 | mm | 0.115 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 34.48 | mm | 0.276 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
