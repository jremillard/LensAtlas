# Miniature camera lens, 6 elements, 4.131 mm, f/2.2

- lens: US10712535B2/embodiment-2
- source: US10712535B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.131
- f_number: 2.2
- half_field_deg: 43.58
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC OPTICS SOLUTIONS PTE. LTD. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.131 mm at f/2.2, with a half field of
43.58 degrees.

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
- Half field: 43.58 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 2.032 | 0.411 | 1.5891 / 61.14 | 1 in the patent, element 1, asphere |
| 3 | 5.509 | 0.04 | air | 2 in the patent, asphere |
| 4 | 3.405 | 0.215 | 1.8929 / 20.36 | 3 in the patent, element 2, asphere |
| 5 | 3.097 | 0.336 | air | 4 in the patent, asphere |
| 6 | -4.368 | 0.21 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -13.977 | 0.118 | air | 6 in the patent, asphere |
| 8 | 6.343 | 0.465 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -21.671 | 0.769 | air | 8 in the patent, asphere |
| 10 | 21.316 | 0.726 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -1.818 | 0.761 | air | 10 in the patent, asphere |
| 12 | -1.653 | 0.25 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 4.557 | 0.197 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.31793 | 4.6226E-03 | 4.608E-03 | -1.4752E-02 | 1.4295E-02 | 1.9286E-03 | -8.1388E-03 | 4.3155E-03 |
| 3 | -76.906 | -9.2274E-03 | -8.8567E-03 | 2.2315E-02 | 1.1505E-02 | -1.4887E-03 | -1.1121E-02 | 6.8204E-03 |
| 4 | -13.255 | -3.7778E-02 | -9.6933E-03 | 2.8147E-02 | 1.6832E-02 | -4.393E-03 | -8.2747E-03 | 1.5223E-03 |
| 5 | 0.39951 | -4.4799E-02 | -3.0923E-02 | 1.3607E-02 | 1.393E-02 | -1.4886E-03 | -8.1695E-03 | 5.1519E-03 |
| 6 | 13.521 | 2.7501E-03 | -6.3969E-04 | -6.6864E-03 | -9.7799E-05 | -1.7114E-03 | 1.4481E-03 | 1.2773E-02 |
| 7 | 96.57 | -3.1071E-02 | 5.5489E-02 | 1.4594E-02 | -1.3432E-02 | -6.7206E-05 | -1.7422E-04 | 1.7845E-03 |
| 8 | -22.007 | -1.0114E-01 | 4.5554E-02 | 2.7391E-05 | -1.1062E-03 | -1.5252E-04 | -2.5074E-04 | 1.0692E-04 |
| 9 | 224.36 | -6.0718E-02 | 9.19E-04 | -5.1357E-03 | 4.4173E-03 | 9.018E-05 | -1.6896E-04 | 1.7389E-04 |
| 10 | 71.723 | -3.2142E-02 | 1.1907E-02 | -3.2913E-03 | -5.5462E-05 | 6.5138E-05 | 1.8835E-05 | -3.4815E-06 |
| 11 | -0.63456 | 2.5581E-02 | 5.8298E-03 | -6.2298E-04 | 1.2833E-06 | -8.4605E-09 | 0 | 0 |
| 12 | -3.3338 | -2.7088E-02 | 5.1597E-03 | 1.5422E-04 | -5.8621E-05 | 1.5716E-06 | 0 | 0 |
| 13 | 0.76003 | -3.4855E-02 | 3.3184E-03 | -1.7372E-04 | 7.7105E-06 | -5.9872E-06 | 8.2866E-07 | -3.3493E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.131 | mm | 0.0165 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.58 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
