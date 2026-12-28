# Miniature camera lens, 5 elements, 2.91 mm, f/2.32

- lens: US8743479B2/embodiment-5
- source: US8743479B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.91
- f_number: 2.32
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.91 mm at f/2.32, with a
half field of 37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.095 | air | stop |
| 2 | 1.56237 | 0.454 | 1.544 / 55.9 | element 1, asphere |
| 3 | -46.5116 | 0.196 | air | asphere |
| 4 | -31.727 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.14521 | 0.088 | air | asphere |
| 6 | 10.9674 | 0.453 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.39771 | 0.36 | air | asphere |
| 8 | -0.70547 | 0.277 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.75228 | 0.199 | air | asphere |
| 10 | 2.4456 | 0.579 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.92544 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.251 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.491915 | -1.8815E-02 | 5.65578E-04 | -3.41684E-01 | 5.67501E-01 | -1.18497E+00 | 8.55185E-02 | 0 |
| 3 | -1 | -1.71726E-01 | -1.75744E-02 | -5.11963E-01 | 4.00015E-01 | -3.7265E-01 | -1.22676E-01 | 0 |
| 4 | 3 | -5.36205E-01 | 6.70737E-01 | -1.59528E+00 | 1.31181E+00 | 1.38079E-02 | 7.84949E-02 | 0 |
| 5 | -17.5471 | -3.06253E-01 | 3.74589E-01 | -4.99372E-01 | -7.81078E-03 | 5.51586E-02 | 8.90428E-03 | 0 |
| 6 | -10.5212 | -2.55552E-01 | 1.17649E-02 | 5.81047E-01 | -1.95665E-01 | -1.69685E+00 | 2.99961E+00 | -1.818E+00 |
| 7 | 1.13459 | 8.74539E-03 | 3.20925E-02 | 1.43316E-01 | 6.53569E-01 | -5.41568E-01 | 1.39046E-01 | 0 |
| 8 | -2.00439 | 2.08121E-01 | -7.31261E-01 | 1.31451E+00 | -1.21433E+00 | 1.31763E-01 | 4.41974E-01 | -3.60085E-01 |
| 9 | -0.758144 | 4.85978E-01 | -3.86229E-01 | 1.22432E-01 | 1.90608E-01 | -1.33932E-01 | -1.53126E-01 | 1.31735E-01 |
| 10 | -20 | -2.20268E-01 | 7.51003E-02 | -5.29865E-02 | 1.37488E-02 | 6.29839E-03 | -4.79716E-04 | -6.61097E-04 |
| 11 | -6.1255 | -1.07242E-01 | 4.96128E-02 | -2.3236E-02 | 6.02179E-03 | -8.37324E-04 | 5.59087E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.91 | mm | 0.0116 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.79 | mm | 0.0223 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.13 | mm | 0.025 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.31 | mm | 0.0185 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.54 | mm | 0.108 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.21 | mm | 0.0257 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
