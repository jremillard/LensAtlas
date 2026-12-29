# Miniature camera lens, 5 elements, 7.85 mm, f/2.8

- lens: US8542448B2/table-9
- source: US8542448B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.85
- f_number: 2.8
- half_field_deg: 38.026
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens, imaging apparatus and
portable terminal device". It has 5 elements and 10 aspheric surfaces. The focal length is 7.85 mm
at f/2.8.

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
- Half field: 38.026 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 4.8213 | 0.8458 | 1.68986 / 53.2 | element 1, asphere |
| 3 | -38.6695 | 0.3755 | air | asphere |
| 4 | -14.6754 | 0.6498 | 1.63171 / 23.3 | element 2, asphere |
| 5 | 8.2683 | 0.5636 | air | asphere |
| 6 | 6.8131 | 0.7726 | 1.68986 / 53.2 | element 3, asphere |
| 7 | 11.3242 | 1.4799 | air | asphere |
| 8 | -30.5361 | 1.1526 | 1.53112 / 55.4 | element 4, asphere |
| 9 | -1.7386 | 0.1 | air | asphere |
| 10 | 7.6734 | 0.6508 | 1.50956 / 56.5 | element 5, asphere |
| 11 | 1.2829 | 1.321 | air | asphere |
| 12 | infinity | 0.3 | 1.51825 / 64.1 |  |
| 13 | infinity | 1.4384 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.646966 | -5.5017647E-04 | -6.8833106E-03 | -4.5247037E-03 | 7.7163825E-03 | -7.8433747E-03 | 1.0132531E-03 | 2.1028385E-03 |
| 3 | 49.970344 | 1.6139535E-03 | -1.2693694E-02 | 2.7263837E-03 | 7.0783232E-05 | 1.0550576E-03 | -9.5987235E-04 | -8.1684998E-04 |
| 4 | 16.46429 | -1.3445563E-03 | 2.9296634E-04 | -3.1935149E-03 | 8.4609496E-03 | 2.8301802E-03 | -4.6626665E-03 | -5.8150984E-04 |
| 5 | 3.8456773 | 3.8751712E-03 | -2.5697336E-02 | 1.6867235E-02 | 3.8646233E-03 | -1.2664045E-03 | -2.3107217E-03 | 5.4549288E-04 |
| 6 | -73.790775 | 4.4620556E-03 | -8.7305846E-03 | -4.7303103E-03 | 1.5778465E-03 | 2.8246002E-04 | -5.6133714E-05 | 4.2694887E-04 |
| 7 | -141.10522 | 2.4118786E-03 | -1.6737707E-02 | 2.3551103E-03 | -8.2249076E-04 | 3.5842203E-04 | 3.4488705E-05 | 3.0920941E-06 |
| 8 | 76.743982 | 7.8253312E-03 | -1.5097634E-02 | 6.6405666E-03 | 4.2045097E-04 | -8.2840305E-04 | -7.2437345E-05 | 7.379528E-05 |
| 9 | -6.7663862 | -3.2573192E-02 | 7.136741E-03 | 1.4801029E-03 | 9.9575764E-04 | -4.5473321E-04 | 3.9704808E-05 | -4.6061678E-06 |
| 10 | -80.872803 | -4.9336909E-02 | 7.1530365E-03 | -1.8864091E-04 | -1.527007E-04 | 1.6927776E-04 | -2.6747389E-06 | -1.0910889E-05 |
| 11 | -4.4972524 | -4.6208757E-02 | 9.1010043E-03 | -1.7382719E-03 | 8.8775751E-04 | -3.0061749E-04 | 2.7408925E-05 | 3.5715602E-06 |

| surface | A10 |
|---|---|
| 2 | -9.438022E-04 |
| 3 | 3.8774723E-04 |
| 4 | 7.5865701E-04 |
| 5 | 4.7340874E-05 |
| 6 | -1.6074689E-04 |
| 7 | 2.2507795E-05 |
| 8 | -5.4170372E-06 |
| 9 | 8.8754797E-07 |
| 10 | 1.2662132E-06 |
| 11 | -6.1424842E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.85 | mm | 0.0314 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.26 | mm | 0.0501 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.28 | mm | 0.0662 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 23.17 | mm | 0.185 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.42 | mm | 0.0274 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
