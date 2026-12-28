# Camera lens, 5 elements, 10.41 mm, f/1.94

- lens: US11860447B2/embodiment-5
- source: US11860447B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.41
- f_number: 1.94
- half_field_deg: 13.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly, imaging
apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is
10.41 mm at f/1.94, with a half field of 13.4 degrees.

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
- Half field: 13.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.294 | air | stop |
| 2 | 3.016 | 1.877 | 1.545 / 56.1 | element 1, asphere |
| 3 | -12.045 | 0.064 | air | asphere |
| 4 | 14.627 | 0.547 | 1.669 / 19.5 | element 2, asphere |
| 5 | 4.234 | 2.839 | air | asphere |
| 6 | -11.801 | 0.3 | 1.544 / 56 | element 3, asphere |
| 7 | 4.174 | 0.057 | air | asphere |
| 8 | infinity | 0.41 | air |  |
| 9 | 11.944 | 0.38 | 1.686 / 18.4 | element 4, asphere |
| 10 | 25.901 | 0.793 | air | asphere |
| 11 | -5.74 | 0.842 | 1.705 / 17 | element 5, asphere |
| 12 | -9.2 | 0.3 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.163 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.39857 | 4.4621E-04 | 6.2624E-05 | 9.7213E-05 | -7.5316E-05 | 2.1853E-05 | -2.9459E-06 | 1.4026E-07 |
| 3 | 17.708 | -3.7706E-03 | 5.3378E-03 | -1.6245E-03 | 2.6328E-04 | -2.3248E-05 | 9.4899E-07 | 0 |
| 4 | -42.155 | -1.5531E-02 | 5.5312E-03 | -2.5901E-04 | -2.7765E-04 | 6.7679E-05 | -4.5687E-06 | 0 |
| 5 | -19.887 | 1.9686E-02 | -1.4456E-02 | 9.0735E-03 | -3.0876E-03 | 5.1169E-04 | -1.9991E-05 | -2.4956E-06 |
| 6 | 30.366 | -4.5947E-02 | -5.4404E-02 | 8.51E-02 | -5.2072E-02 | 1.3151E-02 | -6.2697E-04 | -1.4547E-04 |
| 7 | -36.425 | 1.3158E-02 | -7.4095E-02 | 5.3701E-02 | -1.2002E-02 | -3.7493E-03 | 1.4312E-03 | 0 |
| 9 | 20.199 | -1.1529E-01 | 2.4515E-01 | -4.4186E-01 | 3.9098E-01 | -1.9969E-01 | 5.8242E-02 | -8.6936E-03 |
| 10 | -59 | -1.3109E-01 | 2.9431E-01 | -4.4135E-01 | 3.6149E-01 | -1.7686E-01 | 5.1583E-02 | -8.1554E-03 |
| 11 | -9.6681 | -1.6093E-01 | 2.3813E-01 | -2.1907E-01 | 1.2531E-01 | -4.6899E-02 | 1.1643E-02 | -1.8789E-03 |
| 12 | 0.99798 | -2.3604E-01 | 2.8848E-01 | -2.4694E-01 | 1.4335E-01 | -5.633E-02 | 1.4603E-02 | -2.3752E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 4.966E-04 | 0 |
| 10 | 5.3076E-04 | 0 |
| 11 | 1.8238E-04 | -8.2084E-06 |
| 12 | 2.1833E-04 | -8.6099E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.41 | mm | 0.0416 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.63 | mm | 0.037 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.1 | mm | 0.0728 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.63 | mm | 0.045 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 31.95 | mm | 0.256 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -24.07 | mm | 0.193 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
