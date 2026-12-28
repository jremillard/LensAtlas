# Camera lens, 5 elements, 10 mm, f/2.8

- lens: US10386605B2/embodiment-1
- source: US10386605B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.8
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing assembly, image
capturing apparatus, and electronic device comprising five-lens system having inflection point". It
has 5 elements and 10 aspheric surfaces. The focal length is 10 mm at f/2.8, with a half field of 14
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5 | 1.517 / 64.2 |  |
| 2 | infinity | 1.027 | air |  |
| 3 | infinity | -0.727 | air | stop |
| 4 | 2.583 | 2.335 | 1.544 / 55.9 | element 1, asphere |
| 5 | -175.942 | 0.346 | air | asphere |
| 6 | -2.232 | 0.4 | 1.66 / 20.4 | element 2, asphere |
| 7 | -6.368 | 0.165 | air | asphere |
| 8 | 9.73 | 0.494 | 1.66 / 20.4 | element 3, asphere |
| 9 | -19.22 | 0.375 | air | asphere |
| 10 | -2.008 | 0.511 | 1.66 / 20.4 | element 4, asphere |
| 11 | -2.671 | 0.057 | air | asphere |
| 12 | 95.59 | 0.4 | 1.544 / 55.9 | element 5, asphere |
| 13 | 14.661 | 0.2 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 5.1 | 1.517 / 64.2 |  |
| 17 | infinity | 0.635 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0.34365 | -2.3887E-03 | 1.2932E-05 | -2.8993E-04 | 7.6825E-05 | -1.4469E-05 | 0 |
| 5 | -99 | 2.2264E-02 | -9.0703E-04 | -1.2118E-02 | 8.9939E-03 | -1.887E-03 | 0 |
| 6 | -13.577 | 1.0524E-01 | -1.2145E-01 | 6.5451E-02 | -1.4092E-02 | 4.2756E-04 | 0 |
| 7 | -56.125 | 3.2089E-01 | -4.702E-01 | 4.2664E-01 | -2.634E-01 | 1.0189E-01 | -1.7223E-02 |
| 8 | 28.814 | 1.328E-01 | -3.5569E-01 | 3.8286E-01 | -2.6949E-01 | 1.1273E-01 | -1.925E-02 |
| 9 | 41.023 | 7.4403E-03 | -1.1714E-01 | 1.2701E-01 | -3.9988E-02 | -5.3049E-03 | 4.2574E-03 |
| 10 | -3.2155 | 6.1164E-02 | -1.4157E-01 | 2.1595E-01 | -1.417E-01 | 4.2022E-02 | -4.7881E-03 |
| 11 | -1.8979 | 3.1725E-02 | -1.7387E-02 | 3.2344E-02 | -2.8165E-02 | 1.091E-02 | -1.6218E-03 |
| 12 | 89.439 | -1.4698E-01 | 1.0666E-01 | -8.9684E-02 | 4.1819E-02 | -7.7463E-03 | 3.9728E-04 |
| 13 | 72.076 | -1.1214E-01 | 6.5071E-02 | -4.6684E-02 | 2.243E-02 | -5.6644E-03 | 5.8335E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.41 | mm | 0.0433 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.85 | mm | 0.0788 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -17.67 | mm | 0.141 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -31.91 | mm | 0.255 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
