# Wide-angle lens, 20 elements, -1 mm, f/2

- lens: US10816777B2/example-4
- source: US10816777B2
- example: Example 4, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 20
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -1
- f_number: 2
- half_field_deg: 70.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging optical system, projection-type
display apparatus, and imaging apparatus". It has 20 elements and 6 aspheric surfaces. The focal
length is -1 mm at f/2, with a half field of 70.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 218.526 from surface 1.
- Stop: surface 31.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.7 degrees.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.2611 | 0.7159 | 1.491 / 57.58 | element 1, asphere |
| 2 | -23.2691 | 0.7687 | air | asphere |
| 3 | 13.8526 | 0.5759 | 1.804 / 46.58 | element 2 |
| 4 | 6.3768 | 1.8739 | air |  |
| 5 | 14.1436 | 0.4171 | 1.834 / 37.16 | element 3 |
| 6 | 4.4561 | 2.3492 | air |  |
| 7 | -40.3818 | 0.3177 | 1.6779 / 55.34 | element 4 |
| 8 | 6.7298 | 2.1515 | air |  |
| 9 | -53.7443 | 1.0874 | 1.491 / 57.58 | element 5, asphere |
| 10 | 165.9761 | 0.5617 | air | asphere |
| 11 | 24.9817 | 1.9866 | 1.72825 / 28.46 | element 6 |
| 12 | -9.4218 | 8.9432 | air |  |
| 13 | 16.0529 | 1.4018 | 1.59282 / 68.62 | element 7 |
| 14 | -10.896 | 1.9895 | air |  |
| 15 | 14.7193 | 2.3635 | 1.6779 / 55.34 | element 8 |
| 16 | -5.1814 | 0.4769 | 1.80518 / 25.42 | element 9 |
| 17 | 6.7146 | 0.4155 | air |  |
| 18 | 10.2639 | 1.9082 | 1.497 / 81.61 | element 10 |
| 19 | -8.1363 | 1.7222 | air |  |
| 20 | -10.8826 | 0.9865 | 1.491 / 57.58 | element 11, asphere |
| 21 | -7.31 | 1.8762 | air | asphere |
| 22 | 37.0896 | 1.1785 | 1.84666 / 23.78 | element 12 |
| 23 | -26.6303 | 17.473 | air |  |
| 24 | -69.8886 | 0.4172 | 1.80518 / 25.46 | element 13 |
| 25 | 10.3042 | 3.4185 | 1.65412 / 39.68 | element 14 |
| 26 | -13.7004 | 0.0399 | air |  |
| 27 | 10.8976 | 2.0532 | 1.804 / 46.58 | element 15 |
| 28 | -128.0519 | 6.604 | air |  |
| 29 | 4.097 | 0.3764 | 1.59551 / 39.24 | element 16 |
| 30 | 2.9427 | 0.6475 | air |  |
| 31 | infinity | 1.2913 | air | stop |
| 32 | -2.9434 | 0.3508 | 1.80518 / 25.46 | element 17 |
| 33 | 11.3463 | 1.1823 | 1.59282 / 68.62 | element 18 |
| 34 | -4.6691 | 0.1888 | air |  |
| 35 | 576.6335 | 1.3327 | 1.497 / 81.61 | element 19 |
| 36 | -4.6531 | 2.7712 | air |  |
| 37 | 14.2916 | 1.2849 | 1.80809 / 22.76 | element 20 |
| 38 | -17.7908 | 3.2827 | air |  |
| 39 | infinity | 4.9665 | 1.51633 / 64.14 |  |
| 40 | infinity | -0.000537 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.18482237999 | 1.35392664262E-02 | 2.70737002339E-03 | -1.03804715157E-03 | 7.19423967981E-05 | 1.24101973392E-05 | -2.03944930405E-06 | -3.68106283354E-08 |
| 2 | -10.3050917554 | 2.3319794472E-02 | -2.21898513571E-02 | 2.39424880971E-02 | -1.74243288129E-02 | 8.77983119161E-03 | -3.14813357111E-03 | 8.18543413492E-04 |
| 9 | 0 | 0 | -5.58149190741E-03 | 1.51285581487E-03 | 3.85683652033E-04 | -2.96638461818E-04 | 1.50899421878E-05 | 2.41607920451E-05 |
| 10 | 0 | 0 | -3.03721781367E-03 | 9.18817696757E-04 | 2.55711367844E-04 | -1.87130404732E-04 | 9.00760919064E-06 | 1.52476920822E-05 |
| 20 | 0 | 0 | 7.18722076245E-03 | -3.37561046089E-03 | -6.43285893648E-04 | 6.68593470668E-04 | -1.44184112061E-05 | -7.46646535435E-05 |
| 21 | 0 | 0 | 1.01156907219E-02 | -3.73760997839E-03 | -1.35220728238E-04 | 4.05691393734E-04 | -5.30892649944E-05 | -2.17548263809E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 2.51464391969E-08 | -1.05081597308E-09 | -1.21648849914E-10 | 1.08220581115E-11 | 4.46871029155E-14 | -3.05181338921E-14 | 8.80680080042E-16 |
| 2 | -1.5605310611E-04 | 2.18306904676E-05 | -2.21503936711E-06 | 1.5854818618E-07 | -7.58616811352E-09 | 2.17641152546E-10 | -2.82995998557E-12 |
| 9 | -3.59137369143E-06 | -7.1535660564E-07 | 1.39538295356E-07 | 0 | 0 | 0 | 0 |
| 10 | -2.31846719787E-06 | -4.33623864911E-07 | 8.58827166195E-08 | 0 | 0 | 0 | 0 |
| 20 | 6.83699847994E-06 | 5.04045166949E-06 | -6.20725274296E-07 | -2.09232777282E-07 | 2.56830469388E-08 | 4.95674018105E-09 | -3.91645276238E-10 |
| 21 | 4.14766216477E-06 | 6.05485836758E-07 | -1.43552428746E-07 | -7.10484004368E-09 | 2.70314359847E-09 | -1.01040038728E-11 | -2.28150266294E-11 |

| surface | A17 |
|---|---|
| 1 | 0 |
| 2 | 0 |
| 9 | 0 |
| 10 | 0 |
| 20 | -5.09080923353E-11 |
| 21 | 6.28190270089E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
