# Miniature camera lens, 5 elements, 4.34 mm, f/2.6

- lens: US8537472B2/embodiment-2
- source: US8537472B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.34
- f_number: 2.6
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.34 mm at f/2.6, with a
half field of 32 degrees.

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
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.88469 | 0.386 | 1.544 / 55.9 | element 1, asphere |
| 2 | 30.8642 | 0.051 | air | asphere |
| 3 | infinity | 0.891 | air | stop |
| 4 | -71.3099 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.5569 | 0.147 | air | asphere |
| 6 | 2.30485 | 0.775 | 1.544 / 55.9 | element 3, asphere |
| 7 | 5.1916 | 0.249 | air | asphere |
| 8 | -4.3632 | 1.01 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.05586 | 0.145 | air | asphere |
| 10 | -42.6931 | 0.993 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.29925 | 0.8 | air | asphere |
| 12 | infinity | 0.25 | 1.517 / 64.2 |  |
| 13 | infinity | 0.351 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 4.99063 | -3.92208E-02 | -2.08638E-02 | -2.18111E-02 | 3.30797E-03 | -7.34974E-03 | -4.92551E-03 |
| 2 | -1 | -1.91687E-02 | -2.60587E-02 | 9.08512E-04 | 1.12543E-02 | -5.38484E-02 | 3.45196E-02 |
| 4 | -20 | -1.44597E-03 | -5.28432E-02 | -1.49646E-02 | 4.00857E-02 | -2.93967E-02 | 7.30651E-03 |
| 5 | -7.05287 | -3.45488E-03 | -2.69588E-02 | 1.26018E-02 | -8.69883E-03 | 2.83252E-03 | -1.73844E-04 |
| 6 | -5.58943 | -2.66618E-02 | -3.74225E-03 | 1.72662E-02 | -1.32725E-02 | 3.05728E-03 | -1.11881E-04 |
| 7 | 0.647525 | -2.14588E-02 | -2.37036E-02 | 1.3068E-02 | -3.23042E-03 | 1.92915E-04 | 0 |
| 8 | 4.47636 | 2.41519E-02 | 1.23012E-02 | -2.02889E-02 | 1.48338E-02 | -4.22994E-03 | 4.50017E-04 |
| 9 | -2.90419 | -5.75044E-02 | 2.79589E-02 | -1.0534E-02 | 3.5956E-03 | -3.68254E-04 | 7.88854E-06 |
| 10 | -1 | -1.08944E-02 | -1.28752E-02 | 4.21716E-03 | -7.51399E-04 | -1.5138E-04 | 3.97237E-05 |
| 11 | -6.03741 | -2.68188E-02 | 5.90654E-03 | -1.26548E-03 | 1.27633E-04 | -6.04979E-06 | -3.79679E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.34 | mm | 0.0174 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.82 | mm | 0.0466 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.29 | mm | 0.0423 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.96 | mm | 0.0557 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.31 | mm | 0.0185 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.34 | mm | 0.0187 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
