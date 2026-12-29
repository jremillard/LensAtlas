# Camera lens, 6 elements, 18.61 mm

- lens: US12800884B2/table-7
- source: US12800884B2
- example: Table 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.61
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 6
elements and 12 aspheric surfaces. The focal length is 18.61 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.7388 | 1.2 | 1.535 / 55.73 | element 1, asphere |
| 2 | 7.8463 | 1.2 | air | asphere |
| 3 | infinity | 3 | 1.717 / 29.5 |  |
| 4 | infinity | 3.25 | 1.717 / 29.5 |  |
| 5 | infinity | 2 | air |  |
| 6 | 20.9024 | 0.8668 | 1.544 / 55.99 | element 2, asphere |
| 7 | -6.6007 | 0.5711 | air | stop, asphere |
| 8 | -5.1367 | 0.8 | 1.639 / 23.49 | element 3, asphere |
| 9 | -9.8419 | 0.8 | air | asphere |
| 10 | -3.4906 | 0.789 | 1.661 / 20.38 | element 4, asphere |
| 11 | -3.6985 | 0.1 | air | asphere |
| 12 | 4.8382 | 0.7286 | 1.639 / 23.49 | element 5, asphere |
| 13 | 3.7149 | 0.3625 | air | asphere |
| 14 | 4.2622 | 0.8 | 1.535 / 55.73 | element 6, asphere |
| 15 | 5.091 | 5.4139 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 3.5946 | air |  |
| 18 | infinity | 3.695014 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -8.6837E-05 | -9.8569E-07 | -1.2347E-07 | 0 |
| 2 | 0 | 5.9549E-05 | 2.0603E-07 | 1.9592E-07 | 0 |
| 6 | 0 | 1.8345E-04 | 8.2741E-06 | -1.3488E-06 | -4.747E-07 |
| 7 | 0 | -1.4682E-04 | -4.9832E-06 | 7.1204E-07 | 1.9086E-07 |
| 8 | 0 | 2.289E-04 | 3.6276E-05 | 8.6168E-06 | 2.3967E-06 |
| 9 | 0 | -1.4794E-04 | -3.206E-06 | 3.4719E-06 | 1.4639E-06 |
| 10 | 0 | -2.1454E-04 | -1.7495E-05 | -1.1792E-06 | -4.7828E-07 |
| 11 | 0 | 2.8802E-04 | 2.5376E-05 | 1.8281E-06 | -7.8154E-08 |
| 12 | 0 | 2.6613E-05 | 6.9002E-07 | 2.5975E-07 | -6.1788E-09 |
| 13 | 0 | -2.2587E-05 | -3.1238E-06 | -7.7703E-07 | -6.5644E-08 |
| 14 | 0 | 3.6841E-05 | 6.4672E-06 | 1.0073E-06 | 5.2552E-08 |
| 15 | 0 | 3.6841E-05 | 6.4672E-06 | 1.0073E-06 | 5.2552E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.61 | mm | 0.0744 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 215.989 | mm | 1.73 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.325 | mm | 0.0746 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -18.003 | mm | 0.144 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- The patent contradicts itself: the printed spaces (last air space 3.5946, TTL 25.686) end 3.695 mm
  before the paraxial focus. The image is put at the paraxial focus, in an added plane row.
- Field: the patent prints ImgH = 7.15 and calls it the height of the imaging plane. The rays in its
  drawings end much closer to the axis, so it is not used as the image height.
