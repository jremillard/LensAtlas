# Camera lens, 9 elements, 0.805 mm, f/2.8

- lens: US9696520B2/embodiment-3
- source: US9696520B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.805
- f_number: 2.8
- half_field_deg: 107
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Wide-angle lens". It has 9
elements and 4 aspheric surfaces. The focal length is 0.805 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 107 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.31827 | 3.590254 | 1.834 / 37.160487 | element 1 |
| 2 | 8.199993 | 2.999932 | air |  |
| 3 | 14.18683 | 1.142584 | 1.743299 / 49.221606 | element 2 |
| 4 | 4.747653 | 1.98049 | air |  |
| 5 | 10.5936 | 2.001565 | 1.743299 / 49.221606 | element 3, asphere |
| 6 | 1.518124 | 1.400966 | air | asphere |
| 7 | 14.61463 | 0.4999947 | 1.696797 / 55.532241 | element 4 |
| 8 | 2.725911 | 4.996861 | 1.84666 / 23.77794 | element 5 |
| 9 | -4.690879 | 0.1326738 | air |  |
| 10 | infinity | 0.1373505 | air | stop |
| 11 | -50.00004 | 1.17864 | 1.696797 / 55.532241 | element 6 |
| 12 | -1.807204 | 0.5167029 | 1.84666 / 23.77794 | element 7 |
| 13 | 15.27071 | 0.09996228 | air |  |
| 14 | 4.808219 | 2.034078 | 1.58913 / 61.135024 | element 8 |
| 15 | -8.122065 | 0.8981988 | air |  |
| 16 | 4.04169 | 2.092175 | 1.58913 / 61.135024 | element 9, asphere |
| 17 | -3.981513 | 0.2 | air | asphere |
| 18 | infinity | 0.3 | 1.5168 / 64.167336 |  |
| 19 | infinity | 0.948 | air |  |
| 20 | infinity | 0.5 | 1.5168 / 64.167336 |  |
| 21 | infinity | 0.151991 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 1.899669 | -2.69805E-04 | -1.21194E-04 | 3.65E-06 | 1.39E-07 | -6.78E-09 |
| 6 | -0.9248761 | 3.237759E-03 | -1.67584E-04 | 0 | 4.03E-05 | 0 |
| 16 | -0.9840762 | -3.70541E-04 | 9.57E-05 | 3.43E-05 | -6.13E-06 | 0 |
| 17 | -8.476654 | 5.23031E-03 | 3.13991E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.8054 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
