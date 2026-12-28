# Miniature camera lens, 5 elements, 3.27 mm, f/2.4

- lens: US8917458B2/embodiment-4
- source: US8917458B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.27
- f_number: 2.4
- half_field_deg: 34.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.27 mm at f/2.4, with a
half field of 34.2 degrees.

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
- Half field: 34.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.31509 | 0.418 | 1.544 / 55.9 | element 1, asphere |
| 2 | 18.2777 | 0.063 | air | asphere |
| 3 | infinity | 0.305 | air | stop |
| 4 | 3.8822 | 0.299 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.7287 | 0.18 | air | asphere |
| 6 | 2.28841 | 0.24 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.93211 | 0.1 | air | asphere |
| 8 | 2.3337 | 1.317 | 1.53 / 55.8 | element 4, asphere |
| 9 | -0.96394 | 0.269 | air | asphere |
| 10 | 93.0891 | 0.31 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.86002 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -18.4195 | 1.76703E-01 | -2.22132E-01 | 2.29622E-01 | -1.67242E-01 | 3.40727E-02 | -2.44761E-02 |
| 2 | -1 | -4.8198E-02 | 1.26292E-03 | -5.98842E-02 | 5.09115E-02 | -8.40715E-02 | 1.78437E-03 |
| 4 | -1 | -2.66361E-01 | -6.50718E-02 | 2.60842E-01 | -7.86569E-01 | 8.26478E-01 | -3.8975E-01 |
| 5 | -6.98405 | -1.10667E-01 | -1.12076E-01 | 2.45926E-01 | -4.8235E-01 | 3.19298E-01 | -7.00729E-02 |
| 6 | 1.57036 | -2.28317E-01 | 6.67211E-03 | 2.61237E-01 | -4.71297E-01 | 1.80655E-01 | 2.69011E-02 |
| 7 | -10.1148 | -1.57501E-01 | -9.6409E-02 | 1.07003E-01 | -7.61993E-02 | 4.13872E-02 | -1.18053E-03 |
| 8 | -0.345473 | -6.10272E-02 | 3.974E-02 | -2.11002E-01 | 3.06526E-01 | -1.70593E-01 | 3.32587E-02 |
| 9 | -5.01924 | -5.0695E-02 | 1.52332E-01 | -1.23497E-01 | 6.67318E-02 | -1.67279E-02 | 1.03629E-03 |
| 10 | -20 | -1.23976E-01 | -3.99877E-02 | 3.87206E-02 | -7.44134E-03 | -2.77191E-03 | 9.52056E-04 |
| 11 | -4.9282 | -1.20863E-01 | 4.13124E-02 | -1.18226E-02 | 1.85861E-03 | -2.11589E-04 | 1.60461E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.27 | mm | 0.0131 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.83 | mm | 0.0386 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.07 | mm | 0.0406 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -29.9 | mm | 0.239 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.49 | mm | 0.0119 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.6 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
