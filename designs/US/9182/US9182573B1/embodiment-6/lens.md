# Miniature camera lens, 5 elements, 2.978 mm, f/1.8

- lens: US9182573B1/embodiment-6
- source: US9182573B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.978
- f_number: 1.8
- half_field_deg: 44.24
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Imaging lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 2.978 mm at f/1.8, with a half field of 44.24 degrees.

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
- Half field: 44.237 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.015 | 0.4 | 1.544 / 55.9 | element 1, stop, asphere |
| 2 | 4.839 | 0.22 | air | asphere |
| 3 | 2.606 | 0.22 | 1.65 / 21.4 | element 2, asphere |
| 4 | 1.884 | 0.14 | air | asphere |
| 5 | 9.614 | 0.72 | 1.533 / 55.7 | element 3, asphere |
| 6 | -1.874 | 0.45 | air | asphere |
| 7 | -0.52 | 0.22 | 1.65 / 21.4 | element 4, asphere |
| 8 | -0.753 | 0.03 | air | asphere |
| 9 | 1.055 | 0.83 | 1.544 / 55.9 | element 5, asphere |
| 10 | 1.19 | 0.41 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.5988 | 5.3228E-02 | -2.8536E-02 | 1.1658E-01 | -4.5442E-01 | 6.573E-01 | -3.7589E-01 | 0 |
| 2 | -69.395 | -3.1413E-02 | -2.8939E-02 | -3.6944E-02 | 1.9119E-02 | -6.3199E-02 | 5.5646E-02 | -6.3037E-02 |
| 3 | -6.4913 | -2.8797E-01 | 9.5227E-02 | -5.3124E-02 | -2.8086E-01 | 5.0349E-01 | -3.5586E-01 | 0 |
| 4 | 1.4181 | -3.2068E-01 | 1.136E-01 | -1.2386E-01 | 6.2423E-02 | -4.6362E-02 | 9.9371E-03 | 0 |
| 5 | 24.54 | -7.4252E-02 | -3.8947E-02 | 1.9389E-02 | -1.0012E-01 | 1.3185E-01 | -3.8947E-02 | 0 |
| 6 | 0.30184 | -9.4529E-02 | 5.7925E-02 | -1.9757E-01 | 2.9331E-01 | -1.8935E-01 | 5.0423E-02 | 0 |
| 7 | -3.1818 | -2.317E-01 | 4.1901E-02 | 1.4395E-01 | 3.2088E-02 | -1.3636E-01 | 4.6274E-02 | 0 |
| 8 | -2.9989 | -1.2313E-01 | -1.3239E-02 | 1.2286E-01 | -2.1549E-02 | -4.2833E-02 | 1.6441E-02 | 0 |
| 9 | -8.1413 | -7.2473E-02 | -8.3644E-03 | -1.3865E-03 | 4.2681E-03 | -2.362E-03 | 4.2696E-04 | 0 |
| 10 | -5.1454 | -2.0985E-02 | -1.3366E-02 | 8.2938E-03 | -2.3263E-03 | 3.0755E-04 | -1.6051E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.978 | mm | 0.0119 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.045 | mm | 0.0484 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.901 | mm | 0.0952 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.006 | mm | 0.024 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.118 | mm | 0.0329 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.392 | mm | 0.0431 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
