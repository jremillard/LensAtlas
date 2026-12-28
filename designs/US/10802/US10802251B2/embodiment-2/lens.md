# Camera lens, 5 elements, 10.17 mm, f/3.2

- lens: US10802251B2/embodiment-2
- source: US10802251B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.17
- f_number: 3.2
- half_field_deg: 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly,
image capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 10.17 mm at f/3.2, with a half field of 14.5 degrees.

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
- Half field: 14.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.566 | air | stop |
| 2 | 2.484 | 0.917 | 1.545 / 56 | element 1, asphere |
| 3 | 14.927 | 0.339 | air | asphere |
| 4 | -5.4 | 1.312 | 1.634 / 23.8 | element 2, asphere |
| 5 | 10.901 | 0.075 | air | asphere |
| 6 | 2.968 | 1.22 | 1.634 / 23.8 | element 3, asphere |
| 7 | 2.622 | 0.181 | air | asphere |
| 8 | 6.118 | 0.38 | 1.639 / 23.5 | element 4, asphere |
| 9 | 11.108 | 0.377 | air | asphere |
| 10 | 12.285 | 0.391 | 1.66 / 20.4 | element 5, asphere |
| 11 | 13.236 | 1.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 3.08 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.054787 | -3.8154E-04 | -5.7682E-04 | 9.1033E-04 | -6.271E-04 | 1.6935E-04 | -6.4078E-06 | 0 |
| 3 | 90 | 2.1977E-02 | -2.428E-02 | 2.7722E-02 | -2.1041E-02 | 7.9964E-03 | -1.1681E-03 | 0 |
| 4 | -1.4669 | 5.5546E-02 | -2.5244E-02 | 8.6513E-03 | -2.353E-03 | 5.7301E-04 | -5.5022E-05 | 0 |
| 5 | 35.479 | 6.3873E-02 | -5.4551E-02 | 2.7533E-02 | -4.4088E-03 | -5.0265E-04 | 5.624E-06 | 0 |
| 6 | -0.46147 | -2.8516E-03 | -1.9166E-02 | -1.3417E-02 | 3.2888E-02 | -1.7422E-02 | 2.9088E-03 | 0 |
| 7 | 0.46878 | -2.4315E-02 | -1.7817E-01 | 2.9977E-01 | -2.2918E-01 | 8.5134E-02 | -1.2274E-02 | 0 |
| 8 | -3.3007 | 7.2102E-02 | -4.1735E-01 | 7.673E-01 | -6.6345E-01 | 2.8455E-01 | -5.4949E-02 | 3.1481E-03 |
| 9 | 49.933 | 4.6257E-02 | -4.0315E-01 | 8.8411E-01 | -8.8015E-01 | 4.5129E-01 | -1.1605E-01 | 1.1839E-02 |
| 10 | -27.703 | -4.4115E-02 | -2.7098E-01 | 5.6155E-01 | -5.2637E-01 | 2.597E-01 | -6.4874E-02 | 6.4603E-03 |
| 11 | 48.081 | -6.5778E-02 | -4.6896E-02 | 1.1458E-01 | -1.0164E-01 | 4.6174E-02 | -1.0596E-02 | 9.7017E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.17 | mm | 0.0407 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.33 | mm | 0.0426 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.52 | mm | 0.0442 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 96.22 | mm | 0.77 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 20.71 | mm | 0.166 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 222.84 | mm | 1.78 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
