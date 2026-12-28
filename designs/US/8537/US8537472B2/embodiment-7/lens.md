# Miniature camera lens, 5 elements, 3.77 mm, f/2.6

- lens: US8537472B2/embodiment-7
- source: US8537472B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.77
- f_number: 2.6
- half_field_deg: 35.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.77 mm at f/2.6, with a
half field of 35.2 degrees.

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
- Half field: 35.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.125 | air | stop |
| 2 | 1.84168 | 0.381 | 1.514 / 56.8 | element 1, asphere |
| 3 | 8.5579 | 0.752 | air | asphere |
| 4 | -2.26349 | 0.277 | 1.633 / 23.4 | element 2, asphere |
| 5 | -34.49 | 0.076 | air | asphere |
| 6 | 3.4811 | 0.668 | 1.535 / 56.3 | element 3, asphere |
| 7 | 35.2298 | 0.241 | air | asphere |
| 8 | -100 | 1 | 1.53 / 55.8 | element 4, asphere |
| 9 | -0.91138 | 0.115 | air | asphere |
| 10 | 9.4548 | 0.554 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.80823 | 0.8 | air | asphere |
| 12 | infinity | 0.25 | 1.517 / 64.2 |  |
| 13 | infinity | 0.353 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 1.99394 | -3.53284E-02 | -2.61016E-02 | -7.20449E-02 | 9.84288E-02 | -1.3775E-01 | -2.8661E-02 |
| 3 | -1 | -1.45377E-02 | -2.17183E-02 | -8.3527E-02 | 1.24146E-01 | -1.72628E-01 | -1.72989E-03 |
| 4 | -5.616 | -9.9664E-02 | -5.56686E-02 | -3.56608E-02 | 4.01682E-02 | -6.96351E-02 | 2.59788E-03 |
| 5 | -20 | -5.92327E-02 | 1.01147E-03 | 1.49412E-02 | -1.34768E-02 | 2.33013E-03 | 2.32343E-03 |
| 6 | -20 | -4.98564E-02 | -8.12166E-03 | 1.66372E-02 | -1.37752E-02 | 3.06249E-03 | 2.5175E-04 |
| 7 | -20 | -5.51582E-02 | -2.99425E-02 | 1.11597E-02 | -1.57212E-03 | -2.40801E-04 | 0 |
| 8 | 3 | -3.05034E-02 | 8.96917E-03 | -1.80968E-02 | 1.51277E-02 | -4.24129E-03 | 4.04194E-04 |
| 9 | -3.76398 | -6.01831E-02 | 3.16412E-02 | -1.12687E-02 | 3.85133E-03 | -3.37919E-04 | -2.0035E-05 |
| 10 | -1 | -6.60647E-02 | 7.58942E-04 | 1.40748E-03 | -2.99472E-04 | 7.43205E-05 | -4.25822E-06 |
| 11 | -4.38496 | -3.88346E-02 | 7.01691E-03 | -1.1026E-03 | 9.78561E-05 | -4.30523E-06 | -4.47349E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.77 | mm | 0.0151 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.48 | mm | 0.0358 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.84 | mm | 0.0307 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.17 | mm | 0.0574 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.73 | mm | 0.0138 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.71 | mm | 0.0137 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
