# Camera lens, 5 elements, 10.44 mm, f/2.65

- lens: US10802251B2/embodiment-7
- source: US10802251B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.44
- f_number: 2.65
- half_field_deg: 15.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly,
image capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 10.44 mm at f/2.65, with a half field of 15.3 degrees.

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
- Half field: 15.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.891 | 1.426 | 1.545 / 56 | element 1, asphere |
| 2 | 54.201 | 0.113 | air | asphere |
| 3 | infinity | 0.105 | air | stop |
| 4 | -5.173 | 1.304 | 1.584 / 28.2 | element 2, asphere |
| 5 | -11.95 | 0.232 | air | asphere |
| 6 | 10.999 | 1.072 | 1.671 / 19.5 | element 3, asphere |
| 7 | 2.541 | 0.284 | air | asphere |
| 8 | 7.69 | 0.417 | 1.671 / 19.5 | element 4, asphere |
| 9 | 19.029 | 0.201 | air | asphere |
| 10 | 2.778 | 0.675 | 1.671 / 19.5 | element 5, asphere |
| 11 | 3.874 | 1.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 3.259 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.5605 | -3.3092E-03 | -2.7554E-03 | 1.5147E-03 | -7.8957E-04 | 1.6528E-04 | -1.7197E-05 | 0 |
| 2 | -50 | 1.7725E-02 | -8.8091E-03 | 3.6658E-03 | -1.7776E-03 | 3.6479E-04 | -2.5985E-05 | 0 |
| 4 | -0.10916 | 5.4493E-02 | -2.2919E-02 | 9.5051E-03 | -2.6825E-03 | 3.9679E-04 | -2.1197E-05 | 0 |
| 5 | -40.947 | 7.1704E-02 | -4.6833E-02 | 1.8748E-02 | -1.4308E-03 | -7.4941E-04 | 2.0002E-04 | 0 |
| 6 | -14.554 | 4.7464E-03 | -2.6293E-02 | 7.7305E-03 | 2.1325E-03 | -1.4084E-03 | 2.1308E-04 | 0 |
| 7 | -2.0941 | -8.5528E-02 | 4.2265E-02 | -1.6526E-02 | 2.2076E-03 | -3.8099E-04 | 1.3227E-04 | 0 |
| 8 | 2.0524 | -1.0911E-01 | 7.7378E-02 | -1.0401E-02 | -1.1588E-02 | 2.6692E-03 | 4.8804E-04 | -1.2006E-04 |
| 9 | -29.094 | -1.052E-01 | 9.9634E-02 | -2.012E-02 | -1.3446E-02 | 7.9346E-03 | -1.5428E-03 | 1.0579E-04 |
| 10 | -0.81502 | -5.8998E-02 | 5.1556E-02 | -2.6835E-02 | 8.9433E-03 | -1.8523E-03 | 2.1285E-04 | -1.0297E-05 |
| 11 | -0.91382 | -6.3969E-03 | -7.4863E-03 | 8.5088E-03 | -3.7056E-03 | 9.1649E-04 | -1.3001E-04 | 8.0708E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.44 | mm | 0.0418 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.55 | mm | 0.0444 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.81 | mm | 0.134 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.19 | mm | 0.0415 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 18.96 | mm | 0.152 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 11.73 | mm | 0.0938 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
