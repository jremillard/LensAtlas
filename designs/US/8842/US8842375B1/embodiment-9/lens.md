# Miniature camera lens, 5 elements, 3.9 mm, f/2.57

- lens: US8842375B1/embodiment-9
- source: US8842375B1
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 2.57
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing system". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.9 mm at f/2.57, with a half field of
37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.21 | air | stop |
| 2 | 1.485 | 0.479 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.279 | 0.299 | air | asphere |
| 4 | 2.929 | 0.244 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.925 | 0.231 | air | asphere |
| 6 | -100 | 0.504 | 1.53 / 55.8 | element 3, asphere |
| 7 | -1.989 | 0.308 | air | asphere |
| 8 | -0.842 | 0.347 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.239 | 0.086 | air | asphere |
| 10 | 1.511 | 0.759 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.446 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.747 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.0704 | 1.3155E-01 | -4.8704E-03 | 2.0595E-02 | -1.9156E-02 | 7.1301E-02 | -4.4187E-02 | 0 |
| 3 | -1.7292 | -1.5108E-02 | -1.3431E-02 | 1.3072E-01 | -3.1193E-01 | 3.3663E-01 | -1.5745E-01 | 0 |
| 4 | -28.343 | -1.0326E-01 | -1.5879E-01 | -2.2871E-02 | 2.2353E-01 | -2.7839E-01 | 6.1069E-02 | 0 |
| 5 | 2.3034 | -2.3377E-01 | 9.9852E-02 | -3.3654E-01 | 5.3987E-01 | -4.657E-01 | 1.4141E-01 | 0 |
| 6 | -1 | -3.4194E-02 | -3.4206E-03 | 1.2637E-01 | -1.1683E-01 | 4.1339E-02 | -1.1989E-02 | 0 |
| 7 | -4.6367 | -1.0532E-01 | -1.4602E-01 | 4.2634E-01 | -2.3166E-01 | 3.2435E-02 | 1.3579E-03 | 0 |
| 8 | -3.6086 | -1.788E-02 | -6.2089E-01 | 1.5228E+00 | -1.3455E+00 | 5.4989E-01 | -8.8708E-02 | 0 |
| 9 | -7.7992 | -3.5722E-01 | 3.1716E-01 | -1.4428E-01 | 8.6303E-02 | -3.6078E-02 | 5.3696E-03 | 0 |
| 10 | -2.9213 | -4.0855E-01 | 2.7596E-01 | -1.505E-01 | 5.3101E-02 | -9.0904E-03 | 4.9514E-04 | 1.5456E-05 |
| 11 | -0.61262 | -2.7367E-01 | 1.1584E-01 | -4.3183E-02 | 1.0623E-02 | -1.6834E-03 | 1.5562E-04 | -7.0435E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.56 | mm | 0.0365 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.56 | mm | 0.0765 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.82 | mm | 0.0306 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.17 | mm | 0.0494 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 20.5 | mm | 0.164 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
