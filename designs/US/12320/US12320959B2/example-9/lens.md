# Miniature camera lens, 5 elements, 2.72 mm, f/1.38

- lens: US12320959B2/example-9
- source: US12320959B2
- example: Example 9, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.72
- f_number: 1.38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging system".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.72 mm at f/1.38.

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
- Field: image heights up to 2.1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.26 | air | stop in the patent, stop |
| 2 | 1.6438 | 0.5332 | 1.62 / 23.5 | 1 in the patent, element 1, asphere |
| 3 | 3.917 | 0.2445 | air | 2 in the patent, asphere |
| 4 | -10.3252 | 0.22 | 1.63 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | -20.9459 | 0.2287 | air | 4 in the patent, asphere |
| 6 | 5.0509 | 0.468 | 1.63 / 20.4 | 5 in the patent, element 3, asphere |
| 7 | -11.8626 | 0.2724 | air | 6 in the patent, asphere |
| 8 | -1.3035 | 0.536 | 1.62 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | -0.7816 | 0.1387 | air | 8 in the patent, asphere |
| 10 | -469 | 0.65 | 1.62 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | 1.2713 | 0.4382 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.1616 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1939 | 3.3515E-02 | -1.3496E-01 | 1.0344E+00 | -4.6665E+00 | 1.2295E+01 | -1.9793E+01 | 1.9021E+01 |
| 3 | -58.922 | 6.8748E-02 | 1.0533E-02 | -1.283E+00 | 5.0304E+00 | -1.1148E+01 | 1.4362E+01 | -1.0541E+01 |
| 4 | 94.2597 | -6.5808E-02 | 1.4124E-01 | -1.1196E+00 | 4.2754E+00 | -9.6897E+00 | 1.2754E+01 | -8.8351E+00 |
| 5 | 88.3212 | -8.7968E-02 | -1.8733E-01 | 8.4501E-01 | -2.0418E+00 | 2.5427E+00 | -1.4413E+00 | 4.8103E-01 |
| 6 | -22.3665 | -1.8425E-01 | 1.1686E-01 | -1.1895E+00 | 2.7016E+00 | -3.3127E+00 | 5.5505E-02 | 4.1848E+00 |
| 7 | 5.3073 | -1.1945E-01 | 2.4789E-02 | -1.4415E-01 | -9.3056E-01 | 3.9794E+00 | -7.2512E+00 | 7.3398E+00 |
| 8 | 0.0376 | 4.5695E-02 | 5.0535E-02 | -5.1097E-02 | -1.0897E-01 | 2.1916E-01 | 3.5354E-01 | -7.3176E-01 |
| 9 | -2.1663 | 2.6163E-01 | -1.3026E+00 | 3.2006E+00 | -5.3286E+00 | 6.0371E+00 | -4.415E+00 | 1.9473E+00 |
| 10 | -99 | 3.7527E-01 | -1.3561E+00 | 2.5635E+00 | -3.2508E+00 | 2.7666E+00 | -1.5504E+00 | 5.4698E-01 |
| 11 | -4.5309 | -9.1244E-02 | 5.7211E-02 | -3.0159E-02 | 8.4017E-03 | 3.5135E-04 | -1.0458E-03 | 2.9475E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.0053E+01 | 2.2464E+00 |
| 3 | 4.0465E+00 | -6.1154E-01 |
| 4 | 2.6353E+00 | -1.2329E-01 |
| 5 | -4.7206E-01 | 2.5968E-01 |
| 6 | -3.6948E+00 | 1.0036E+00 |
| 7 | -3.8651E+00 | 8.1989E-01 |
| 8 | 4.2109E-01 | -8.0765E-02 |
| 9 | -4.6057E-01 | 4.3406E-02 |
| 10 | -1.0963E-01 | 9.4761E-03 |
| 11 | -3.0063E-05 | 6.2041E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.72 | mm | 0.0109 | printed | TABLE-US-00017 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.21 | mm | 0.0337 | printed | TABLE-US-00017 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -32.41 | mm | 0.259 | printed | TABLE-US-00017 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.65 | mm | 0.0452 | printed | TABLE-US-00017 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.27 | mm | 0.0182 | printed | TABLE-US-00017 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.05 | mm | 0.0164 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, aspheric
  terms.
- Field: the plots of the patent are labelled up to this height.
