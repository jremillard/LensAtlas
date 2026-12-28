# Wide-angle lens, 4 elements, 0.81 mm, f/2.4

- lens: US8089698B1/embodiment-1
- source: US8089698B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.81
- f_number: 2.4
- half_field_deg: 82.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Wide-angle optical lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 0.81 mm at f/2.4, with a half field
of 82.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 82.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.4086 | 2.013 | 1.532 / 56 | element 1, asphere |
| 2 | 0.67603 | 1.255 | air | asphere |
| 3 | 1.63674 | 2.2 | 1.632 / 23 | element 2, asphere |
| 4 | 7.5566 | 0.18 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 5.6678 | 1.1 | 1.512 / 57 | element 3, asphere |
| 7 | -1.96228 | 0.119 | air | asphere |
| 8 | 3.499 | 0.875 | 1.512 / 57 | element 4, asphere |
| 9 | -1.69859 | 0.346 | air | asphere |
| 10 | infinity | 0.7 | 1.517 / 64.2 |  |
| 11 | infinity | 0.357 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 11.6699 | -7.86024E-04 | 1.01292E-05 | -2.17169E-08 | -1.35954E-09 |
| 2 | -0.915435 | -2.25124E-02 | -1.18595E-02 | 5.53539E-04 | -4.51931E-04 |
| 3 | -0.759798 | 5.54495E-03 | -1.32088E-03 | 1.11459E-03 | 2.81119E-06 |
| 4 | 83.0401 | 5.72479E-02 | -2.84834E-02 | -1.38442E-02 | 0 |
| 6 | 0 | -3.2069E-02 | 3.86244E-02 | -4.79236E-02 | 0 |
| 7 | -0.784868 | -2.31457E-02 | -1.77835E-01 | 1.33159E-01 | -4.15319E-02 |
| 8 | 0 | -5.37562E-02 | -2.19068E-02 | -2.43482E-03 | -2.38678E-03 |
| 9 | 0 | 1.03804E-01 | 1.47059E-02 | -3.17488E-02 | 8.13593E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.81 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.34 | mm | 0.0107 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.89 | mm | 0.0231 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.99 | mm | 0.0239 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.37 | mm | 0.019 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
