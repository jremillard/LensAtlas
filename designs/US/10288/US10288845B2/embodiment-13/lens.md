# Camera lens, 5 elements, 11.5 mm, f/2.65

- lens: US10288845B2/embodiment-13
- source: US10288845B2
- example: Embodiment 13, TABLE-US-00036 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.5
- f_number: 2.65
- half_field_deg: 12.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 11.5 mm at f/2.65, with a half field of 12.8 degrees.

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
- Half field: 12.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.831 | air | stop |
| 2 | 3.141 | 2.257 | 1.545 / 56 | element 1, asphere |
| 3 | 124.053 | 0.228 | air | asphere |
| 4 | -131.058 | 0.335 | 1.671 / 19.3 | element 2, asphere |
| 5 | 6.517 | 0.987 | air | asphere |
| 6 | -7.18 | 0.45 | 1.671 / 19.3 | element 3, asphere |
| 7 | 60.501 | 0.131 | air | asphere |
| 8 | 3.586 | 1.004 | 1.671 / 19.3 | element 4, asphere |
| 9 | 10.785 | 0.882 | air | asphere |
| 10 | -6.967 | 0.304 | 1.544 / 56 | element 5, asphere |
| 11 | -46.512 | 0.5 | air | asphere |
| 12 | infinity | 0.5 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 2.999 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.20465 | -3.7153E-04 | 1.641E-04 | -1.1085E-04 | 2.7014E-05 | -4.1834E-06 | 0 | 0 |
| 3 | -99 | -1.1738E-03 | 4.2343E-03 | -1.9994E-03 | 2.4212E-04 | -7.1362E-06 | 0 | 0 |
| 4 | 99 | 2.6179E-02 | -1.3145E-02 | 4.5348E-03 | -6.9219E-04 | 4.0785E-05 | 0 | 0 |
| 5 | -99 | 8.3676E-02 | -5.7829E-02 | 2.564E-02 | -6.1403E-03 | 7.8269E-04 | 0 | 0 |
| 6 | 10.736 | 1.4383E-01 | -1.4839E-01 | 8.507E-02 | -3.1839E-02 | 7.2324E-03 | -6.9795E-04 | 0 |
| 7 | 99 | 1.7605E-01 | -2.2593E-01 | 1.5322E-01 | -6.0942E-02 | 1.3044E-02 | -1.14E-03 | 0 |
| 8 | 2.4607 | 1.7759E-02 | -7.7333E-02 | 7.1251E-02 | -3.0705E-02 | 6.5606E-03 | -5.7494E-04 | 0 |
| 9 | 25.526 | -4.4855E-02 | 3.3506E-02 | -2.0559E-02 | 1.5927E-02 | -6.8386E-03 | 1.6941E-03 | -1.9241E-04 |
| 10 | 16.21 | -1.022E-01 | 4.2439E-02 | -6.885E-03 | -3.2846E-03 | 3.7871E-03 | -1.3151E-03 | 1.6298E-04 |
| 11 | -99 | -8.4882E-02 | 4.5469E-02 | -2.3982E-02 | 1.1195E-02 | -3.7954E-03 | 7.5551E-04 | -6.8348E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.5 | mm | 0.051 | printed | TABLE-US-00036 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.88 | mm | 0.047 | printed | TABLE-US-00036 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.24 | mm | 0.0739 | printed | TABLE-US-00036 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.54 | mm | 0.0763 | printed | TABLE-US-00036 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.58 | mm | 0.0606 | printed | TABLE-US-00036 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.1 | mm | 0.121 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
