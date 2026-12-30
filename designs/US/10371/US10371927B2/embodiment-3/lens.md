# Miniature camera lens, 6 elements, 7.01 mm, f/2.8

- lens: US10371927B2/embodiment-3
- source: US10371927B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.01
- f_number: 2.8
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 7.01 mm at f/2.8, with a half field of 17.5 degrees.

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
- Half field: 17.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.562 | air | stop |
| 2 | 1.693 | 0.934 | 1.544 / 55.9 | element 1, asphere |
| 3 | -4.689 | 0.059 | air | asphere |
| 4 | -13.477 | 0.308 | 1.639 / 23.5 | element 2, asphere |
| 5 | 4.074 | 0.498 | air | asphere |
| 6 | -8.504 | 0.24 | 1.544 / 55.9 | element 3, asphere |
| 7 | 4.31 | 0.838 | air | asphere |
| 8 | 3.085 | 0.28 | 1.65 / 21.4 | element 4, asphere |
| 9 | 2.563 | 0.79 | air | asphere |
| 10 | -9.83 | 0.772 | 1.65 / 21.4 | element 5, asphere |
| 11 | -1.932 | 0.199 | air | asphere |
| 12 | -1.016 | 0.3 | 1.583 / 30.2 | element 6, asphere |
| 13 | -2.798 | 0.3 | air | asphere |
| 14 | infinity | 0.238 | 1.517 / 64.2 |  |
| 15 | infinity | 0.308 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.13782 | 1.1137E-02 | -8.0834E-03 | 1.9059E-02 | -1.6088E-02 | 5.7825E-03 | 0 |
| 3 | -18.378 | -5.5895E-04 | 6.1599E-02 | -7.9476E-02 | 6.2299E-02 | -1.8987E-02 | 0 |
| 4 | -90 | -7.3809E-02 | 1.7163E-01 | -1.4547E-01 | 1.0308E-01 | -3.8693E-02 | 0 |
| 5 | 0.88154 | -8.1994E-02 | 2.486E-01 | -2.4903E-01 | 3.2442E-01 | -1.6464E-01 | 6.9474E-03 |
| 6 | -36.895 | 7.1702E-02 | 6.2575E-02 | 5.1898E-03 | 7.5371E-03 | -2.6301E-02 | 0 |
| 7 | 14.676 | 7.1109E-02 | 6.6739E-02 | -1.2188E-01 | 1.5978E-01 | -9.768E-02 | 0 |
| 8 | -26.168 | -7.5326E-03 | -3.2116E-03 | -3.1266E-03 | -7.1286E-04 | 0 | 0 |
| 9 | -17.283 | 7.2144E-03 | 6.8522E-03 | 1.3383E-03 | -1.6455E-03 | 0 | 0 |
| 10 | 41.904 | -1.1153E-02 | -6.106E-02 | 3.3709E-02 | -9.7092E-03 | 1.5049E-03 | 1.004E-04 |
| 11 | -29.068 | -3.6939E-02 | -5.8077E-02 | 3.7283E-02 | -1.1937E-02 | 1.414E-03 | 1.4015E-05 |
| 12 | -9.0207 | -2.333E-01 | 1.824E-01 | -7.0186E-02 | 1.3185E-02 | -9.451E-04 | 2.0956E-06 |
| 13 | -0.93538 | -1.5854E-01 | 1.3931E-01 | -5.4561E-02 | 1.1524E-02 | -1.3406E-03 | 6.437E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.01 | mm | 0.028 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.41 | mm | 0.0193 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.86 | mm | 0.0389 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.22 | mm | 0.0418 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -29.54 | mm | 0.236 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.57 | mm | 0.0286 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.92 | mm | 0.0234 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the radius of surface 6 is -8.504; the patent prints -8.604. US9726858B2
  prints the same lens with -8.504. Only then do the printed focal lengths 7.01 of the lens and
  -5.22 of element 3 come out (7.010 and -5.223 instead of 6.983 and -5.244).
