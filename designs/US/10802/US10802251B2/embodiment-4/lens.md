# Camera lens, 5 elements, 10.05 mm, f/2.81

- lens: US10802251B2/embodiment-4
- source: US10802251B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.05
- f_number: 2.81
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly,
image capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 10.05 mm at f/2.81, with a half field of 15 degrees.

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
- Half field: 15.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.378 | air | stop |
| 2 | 3.345 | 1.734 | 1.545 / 56 | element 1, asphere |
| 3 | -6.273 | 0.103 | air | asphere |
| 4 | -2.948 | 1.321 | 1.584 / 28.2 | element 2, asphere |
| 5 | -6.314 | 0.05 | air | asphere |
| 6 | 7.214 | 1.22 | 1.614 / 26 | element 3, asphere |
| 7 | 4.731 | 0.259 | air | asphere |
| 8 | -21.277 | 0.45 | 1.66 / 20.4 | element 4, asphere |
| 9 | -12.283 | 0.449 | air | asphere |
| 10 | -10.369 | 0.528 | 1.607 / 26.6 | element 5, asphere |
| 11 | 14.09 | 1.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 2.309 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.30436 | -3.5871E-03 | -1.3853E-03 | 8.2202E-04 | -5.5094E-04 | 1.2964E-04 | -1.2546E-05 | 0 |
| 3 | 0.0071819 | 1.8577E-02 | -9.594E-03 | 2.514E-03 | -1.3764E-03 | 4.7692E-04 | -5.9025E-05 | 0 |
| 4 | -2.4292 | 5.7242E-02 | -2.5029E-02 | 8.2219E-03 | -2.3185E-03 | 4.8426E-04 | -4.9141E-05 | 0 |
| 5 | 6.332 | 5.9857E-02 | -5.5544E-02 | 2.7013E-02 | -4.8301E-03 | -4.2629E-04 | 1.6619E-04 | 0 |
| 6 | -4.951 | -4.3137E-03 | -2.8306E-02 | 1.936E-03 | 1.1705E-02 | -5.6042E-03 | 7.7314E-04 | 0 |
| 7 | 1.8792 | -4.7801E-02 | 2.6364E-02 | -6.0729E-02 | 5.687E-02 | -2.1169E-02 | 2.7368E-03 | 0 |
| 8 | -3.3011 | -7.128E-03 | 2.0676E-03 | -2.6483E-03 | 1.0121E-02 | -8.2585E-03 | 2.4845E-03 | -2.6191E-04 |
| 9 | 50 | -4.5124E-02 | 4.9526E-02 | -1.2156E-02 | 1.5209E-02 | -2.3115E-02 | 1.1039E-02 | -1.6796E-03 |
| 10 | -27.703 | -1.4936E-01 | 5.1152E-02 | 4.294E-02 | -5.8107E-02 | 2.0717E-02 | -9.8631E-04 | -4.9837E-04 |
| 11 | 48.104 | -9.959E-02 | 6.2825E-02 | -2.5598E-02 | 2.2602E-03 | 2.2008E-03 | -7.772E-04 | 7.5921E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.05 | mm | 0.0402 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.28 | mm | 0.0342 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.07 | mm | 0.0886 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -27.54 | mm | 0.22 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 43.17 | mm | 0.345 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.76 | mm | 0.0781 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
