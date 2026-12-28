# Wide-angle lens, 7 elements, 1.09 mm, f/2.16

- lens: US10996444B2/embodiment-1
- source: US10996444B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.09
- f_number: 2.16
- half_field_deg: 94.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging apparatus and electronic device". It has 7 elements and 12 aspheric surfaces. The
focal length is 1.09 mm at f/2.16, with a half field of 94.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 94.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.005 | 0.85 | 1.589 / 61.3 | element 1 |
| 2 | 2.846 | 1.87 | air |  |
| 3 | -46.127 | 0.7 | 1.544 / 55.9 | element 2, asphere |
| 4 | 1.216 | 1.167 | air | asphere |
| 5 | -4.523 | 0.65 | 1.544 / 56 | element 3, asphere |
| 6 | 6.856 | 0.05 | air | asphere |
| 7 | 3.373 | 1.118 | 1.632 / 23.6 | element 4, asphere |
| 8 | -7.06 | 0.05 | air | asphere |
| 9 | 2.062 | 0.794 | 1.515 / 60.6 | element 5, asphere |
| 10 | -11.261 | -0.041 | air | asphere |
| 11 | infinity | 0.18 | air | stop |
| 12 | 3.718 | 0.671 | 1.639 / 23.5 | element 6, asphere |
| 13 | 0.785 | 0.01 | 1.55 / 43.9 | asphere |
| 14 | 0.693 | 2.625 | 1.534 / 55.9 | element 7, asphere |
| 15 | -3.098 | 0.8 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.2 | air |  |
| 18 | infinity | 0.4 | 1.517 / 64.2 |  |
| 19 | infinity | 0.104 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 90 | 8.748E-03 | -3.8317E-03 | 2.0968E-03 | -5.5985E-04 | 7.4883E-05 | -3.9686E-06 |
| 4 | -0.28881 | -4.2587E-02 | -2.7218E-03 | -2.7222E-02 | 4.3407E-02 | -2.9217E-02 | 7.3501E-03 |
| 5 | 0.90777 | -1.807E-01 | 3.8031E-02 | 4.6708E-03 | 2.6697E-03 | 2.5448E-29 | 0 |
| 6 | 32.674 | -1.6712E-01 | 7.8629E-02 | -2.0414E-02 | 1.6913E-03 | 2.8855E-29 | 0 |
| 7 | 5.2433 | -2.6939E-02 | -8.3418E-03 | 3.0754E-03 | -6.63E-03 | 2.5127E-29 | 0 |
| 8 | -90 | 8.5932E-04 | -3.4253E-03 | 1.8548E-02 | -1.6382E-02 | 2.5127E-29 | 0 |
| 9 | -0.56681 | 9.9483E-03 | -3.9098E-03 | 3.9793E-02 | 4.6365E-03 | 2.5127E-29 | -1.8984E-33 |
| 10 | 90 | -2.2384E-01 | 3.4382E-01 | -2.4682E-01 | 1.4749E-01 | 4.1565E-03 | -1.8984E-33 |
| 12 | -90 | -6.5434E-02 | -1.3481E-01 | 4.4396E-01 | -5.0682E-01 | 2.3668E-01 | 0 |
| 13 | -0.53404 | -2.9739E-01 | 1.5612E-01 | -9.1886E-02 | 5.6614E-02 | -6.3164E-02 | 0 |
| 14 | -0.84822 | -5.4899E-01 | 9.4604E-01 | -1.2498E+00 | 1.0367E+00 | -3.4067E-01 | 0 |
| 15 | -12.527 | -2.4036E-02 | 6.53E-03 | 2.7652E-03 | -5.5232E-03 | 2.2901E-03 | -3.4799E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.09 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.56 | mm | 0.0525 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.17 | mm | 0.0174 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.91 | mm | 0.0393 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.77 | mm | 0.0302 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.45 | mm | 0.0276 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.71 | mm | 0.0137 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 1.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, focal
  lengths of the elements, aspheric terms, which surfaces belong to an element.
- Table 2 leaves A14 cells blank without showing which. The values are read as surfaces 3 and 4, and
  -3.4799e-4 as surface 15; this assignment was chosen by ray trace.
