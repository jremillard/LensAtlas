# Miniature camera lens, 6 elements, 4.33 mm, f/1.75

- lens: US10613297B2/embodiment-8
- source: US10613297B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.33
- f_number: 1.75
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.33 mm at f/1.75, with a half field of 38.8 degrees.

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
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.426 | air | stop |
| 2 | 1.848 | 0.738 | 1.545 / 56.1 | element 1, asphere |
| 3 | 8.415 | 0.058 | air | asphere |
| 4 | 9.461 | 0.24 | 1.66 / 20.4 | element 2, asphere |
| 5 | 4.367 | 0.203 | air | asphere |
| 6 | infinity | 0.187 | air |  |
| 7 | 11.28 | 0.673 | 1.66 / 20.4 | element 3, asphere |
| 8 | 11.553 | 0.139 | air | asphere |
| 9 | -3.958 | 0.775 | 1.544 / 56 | element 4, asphere |
| 10 | -1.786 | 0.05 | air | asphere |
| 11 | 2.914 | 0.372 | 1.66 / 20.4 | element 5, asphere |
| 12 | 2.334 | 0.642 | air | asphere |
| 13 | 3.526 | 0.38 | 1.544 / 56 | element 6, asphere |
| 14 | 1.488 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.326 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.065052 | -2.5516E-03 | 1.0577E-03 | 1.9692E-03 | -1.3607E-02 | 1.3231E-02 | -5.6575E-03 | 0 |
| 3 | -77.344 | -1.1621E-01 | 1.5584E-01 | -3.8191E-02 | -7.8799E-02 | 5.7178E-02 | -1.2269E-02 | 0 |
| 4 | -58.57 | -1.745E-01 | 3.0675E-01 | -1.6444E-01 | -2.034E-02 | 5.5408E-02 | -1.4416E-02 | 0 |
| 5 | -23.37 | -6.5122E-02 | 1.9518E-01 | -2.0803E-01 | 1.8595E-01 | -1.205E-01 | 4.248E-02 | 0 |
| 7 | -15.54 | -1.0615E-01 | 2.6041E-02 | -7.5813E-02 | 6.1525E-02 | -8.5743E-03 | -3.239E-02 | 2.0176E-02 |
| 8 | -11.686 | -5.0526E-02 | -2.5498E-02 | 3.8512E-02 | -4.3106E-02 | 2.9108E-02 | -1.0455E-02 | 1.7213E-03 |
| 9 | -2.7582 | 2.8184E-02 | -3.2613E-02 | 4.3592E-02 | -2.1285E-02 | 5.1854E-03 | -5.7246E-04 | 0 |
| 10 | -1.5672 | -2.8072E-02 | 2.8143E-02 | -2.1728E-02 | 1.9173E-02 | -6.228E-03 | 6.1676E-04 | 1.3154E-05 |
| 11 | 0.63243 | -9.8273E-02 | 8.6602E-03 | -2.6327E-03 | 8.5939E-04 | -9.9411E-04 | 2.2584E-04 | 0 |
| 12 | -0.91983 | -9.3844E-02 | 1.3072E-02 | 2.8684E-03 | -3.5064E-03 | 1.1376E-03 | -1.5796E-04 | 8.135E-06 |
| 13 | -8.4305 | -2.7869E-01 | 1.4299E-01 | -5.3328E-02 | 1.4423E-02 | -2.4113E-03 | 2.1757E-04 | -8.0844E-06 |
| 14 | -6.8013 | -1.3564E-01 | 6.0282E-02 | -1.991E-02 | 4.279E-03 | -5.5042E-04 | 3.7826E-05 | -1.0466E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.33 | mm | 0.0173 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.18 | mm | 0.0334 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.52 | mm | 0.1 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 365.7 | mm | 2.93 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.32 | mm | 0.0426 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -23.87 | mm | 0.191 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.06 | mm | 0.0405 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
