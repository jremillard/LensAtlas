# Miniature camera lens, 6 elements, 4.707 mm, f/1.6

- lens: US10054767B2/embodiment-5
- source: US10054767B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.707
- f_number: 1.6
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.707 mm at
f/1.6, with a half field of 40 degrees.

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
- Half field: 40.001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 7.855838957 | 0.8 | 1.544 / 55.96 | element 1, asphere |
| 3 | -11.61581333 | 0 | air | asphere |
| 4 | infinity | 0.075 | air |  |
| 5 | 4.260491116 | 0.325 | 1.584 / 29.88 | element 2, asphere |
| 6 | 3.084627113 | 0.494 | air | asphere |
| 7 | 5.359626372 | 0.325 | 1.642 / 22.46 | element 3, asphere |
| 8 | 2.554763888 | 0.116 | air | asphere |
| 9 | 2.953547895 | 0.845 | 1.544 / 55.96 | element 4, asphere |
| 10 | -16.95896892 | 0.35 | air | asphere |
| 11 | -2.611639694 | 1.531 | 1.544 / 55.96 | element 5, asphere |
| 12 | -1.388955716 | 0.05 | air | asphere |
| 13 | 2.866755728 | 0.923 | 1.642 / 22.46 | element 6, asphere |
| 14 | 1.306378913 | 0.906 | air | asphere |
| 15 | infinity | 0.269 | 1.517 / 64.13 |  |
| 16 | infinity | 1.081 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -77.69008 | 1.663951E-02 | -9.609908E-03 | -2.641415E-03 | 6.180458E-03 | -4.19643E-03 | 1.344448E-03 | -1.78789E-04 |
| 3 | -22.94206 | 8.752681E-02 | -2.031369E-01 | 2.121885E-01 | -1.343413E-01 | 5.084074E-02 | -1.061141E-02 | 9.316844E-04 |
| 5 | -89.98595 | 2.281024E-01 | -3.856682E-01 | 3.526392E-01 | -2.012232E-01 | 6.888647E-02 | -1.272821E-02 | 9.332312E-04 |
| 6 | -52.54363 | 2.004239E-01 | -2.946639E-01 | 2.44579E-01 | -1.343813E-01 | 4.576307E-02 | -8.730773E-03 | 7.003246E-04 |
| 7 | 3.012059 | -5.819287E-02 | 3.723602E-02 | -5.766727E-02 | 4.241138E-02 | -1.802699E-02 | 3.947455E-03 | -3.328407E-04 |
| 8 | -1.47434 | -9.162777E-02 | 6.242696E-02 | -5.017373E-02 | 2.542794E-02 | -7.513155E-03 | 1.170586E-03 | -7.327687E-05 |
| 9 | -3.077811 | -4.358891E-02 | 3.664333E-02 | -2.31598E-02 | 9.244855E-03 | -2.186457E-03 | 2.668437E-04 | -1.28305E-05 |
| 10 | -29.97759 | -7.214742E-03 | 1.250568E-02 | -9.337641E-03 | 4.117993E-03 | -9.68485E-04 | 1.116607E-04 | -5.119732E-06 |
| 11 | -1.699552 | 1.168022E-02 | 5.524252E-03 | -7.489727E-03 | 4.488701E-03 | -1.164451E-03 | 1.385786E-04 | -6.301366E-06 |
| 12 | -4.432222 | -6.741678E-02 | 3.851271E-02 | -1.709735E-02 | 4.932851E-03 | -8.217596E-04 | 7.399863E-05 | -2.799431E-06 |
| 13 | -0.5486023 | -2.869136E-02 | 3.231687E-03 | -1.1142E-03 | 2.869713E-04 | -4.32797E-05 | 3.339807E-06 | -1.003529E-07 |
| 14 | -4.576987 | 1.491198E-03 | -3.675809E-03 | 8.906586E-04 | -1.214585E-04 | 9.503187E-06 | -3.956757E-07 | 6.852189E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.707 | mm | 0.0188 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.705 | mm | 0.0696 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -21.194 | mm | 0.17 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.898 | mm | 0.0632 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.675 | mm | 0.0374 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.766 | mm | 0.0301 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.829 | mm | 0.0386 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated -7.96477): focal length is at the 555 nm reference
  wavelength, the printed index 1.642/22.46 is d line; at 555 nm it is about 0.9% shorter.
