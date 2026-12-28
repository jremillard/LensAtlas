# Wide-angle lens, 6 elements, 2.2 mm, f/1.98

- lens: US9176300B2/embodiment-5
- source: US9176300B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.2
- f_number: 1.98
- half_field_deg: 60.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, imaging
device and vehicle photographing device". It has 6 elements and 8 aspheric surfaces. The focal
length is 2.2 mm at f/1.98, with a half field of 60.1 degrees.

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
- Half field: 60.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.136 | 0.5 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.016 | 2.665 | air | asphere |
| 3 | -4.337 | 2.008 | 1.64 / 23.3 | element 2, asphere |
| 4 | -3.544 | 0.05 | air | asphere |
| 5 | infinity | 0.436 | air | stop |
| 6 | 5.416 | 1.359 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.62 | 0.607 | air | asphere |
| 8 | -6.136 | 0.5 | 1.847 / 23.8 | element 4 |
| 9 | 2.857 | 0.005 | air |  |
| 10 | 2.857 | 1.988 | 1.804 / 46.5 | element 5 |
| 11 | -5.039 | 0.158 | air |  |
| 12 | 4.107 | 0.4 | 1.64 / 23.3 | element 6, asphere |
| 13 | 2.617 | 0.891 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 1.134 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.1541 | 3.8522E-04 | -5.1583E-06 | -6.7867E-07 | 9.0395E-08 | 0 | 0 |
| 2 | -0.60673 | 4.6191E-03 | -4.685E-04 | 3.8253E-04 | -5.4389E-05 | 0 | 0 |
| 3 | 1.6408 | -7.713E-03 | 4.7042E-04 | 6.0696E-04 | -3.7312E-05 | 0 | 0 |
| 4 | -4.3443 | 2.5786E-03 | 1.4324E-03 | 2.7411E-04 | 3.5038E-04 | 0 | 0 |
| 6 | 1.5634 | 5.9646E-03 | -2.9956E-03 | 5.4099E-04 | -3.872E-05 | 0 | 0 |
| 7 | 0.012433 | 1.93E-03 | 1.031E-03 | -1.4537E-04 | 5.3552E-05 | 0 | 0 |
| 12 | -16.503 | -3.4957E-02 | -1.0512E-02 | 5.8275E-03 | -1.742E-03 | 2.9026E-04 | -1.8684E-05 |
| 13 | -1.7156 | -5.4877E-02 | 5.3837E-03 | 1.2855E-03 | -5.399E-04 | 9.4559E-05 | -6.0587E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.45 | mm | 0.0356 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 15.24 | mm | 0.122 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.45 | mm | 0.0276 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.25 | mm | 0.018 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.55 | mm | 0.0204 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -12.6 | mm | 0.101 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
