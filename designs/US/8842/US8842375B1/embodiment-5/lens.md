# Miniature camera lens, 5 elements, 3.96 mm, f/2.2

- lens: US8842375B1/embodiment-5
- source: US8842375B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.96
- f_number: 2.2
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing system". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.96 mm at f/2.2, with a half field of
39.2 degrees.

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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.279 | air | stop |
| 2 | 1.63 | 0.444 | 1.565 / 57.7 | element 1, asphere |
| 3 | 3.629 | 0.37 | air | asphere |
| 4 | 3.2 | 0.269 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.054 | 0.223 | air | asphere |
| 6 | 110.107 | 0.579 | 1.565 / 57.7 | element 3, asphere |
| 7 | -2.078 | 0.276 | air | asphere |
| 8 | -0.954 | 0.377 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.411 | 0.142 | air | asphere |
| 10 | 1.785 | 0.897 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.571 | 0.649 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.678 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.3404 | 1.0466E-01 | -2.3653E-03 | 6.6135E-03 | -1.0664E-02 | 3.148E-02 | -1.9778E-02 | 0 |
| 3 | -0.95786 | -1.1077E-02 | -1.9563E-02 | 8.0021E-02 | -1.5129E-01 | 1.3056E-01 | -6.2895E-02 | 0 |
| 4 | -30 | -8.7269E-02 | -1.0911E-01 | -2.8631E-02 | 1.1174E-01 | -1.1422E-01 | 2.3309E-02 | 0 |
| 5 | 2.1406 | -1.8386E-01 | 6.843E-02 | -1.9094E-01 | 2.6403E-01 | -1.9753E-01 | 5.2537E-02 | 0 |
| 6 | -1 | -1.1964E-02 | 8.1812E-03 | 7.1734E-02 | -6.0382E-02 | 1.6754E-02 | -2.9914E-03 | 0 |
| 7 | -7.0649 | -8.6115E-02 | -9.8008E-02 | 2.4703E-01 | -1.1318E-01 | 1.3743E-02 | -2.4281E-05 | 0 |
| 8 | -3.7137 | -6.3228E-03 | -4.2004E-01 | 8.771E-01 | -6.6232E-01 | 2.3112E-01 | -3.1726E-02 | 0 |
| 9 | -7.8711 | -2.7839E-01 | 2.1403E-01 | -8.3059E-02 | 4.2521E-02 | -1.5163E-02 | 1.9284E-03 | 0 |
| 10 | -3.7328 | -3.1807E-01 | 1.8652E-01 | -8.6756E-02 | 2.6113E-02 | -3.8199E-03 | 1.7742E-04 | 4.8208E-06 |
| 11 | -0.63054 | -2.1034E-01 | 7.7739E-02 | -2.4875E-02 | 5.2344E-03 | -7.0816E-04 | 5.5881E-05 | -2.1019E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.96 | mm | 0.0158 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.85 | mm | 0.0388 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.86 | mm | 0.0789 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.62 | mm | 0.029 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.79 | mm | 0.0543 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 53.1 | mm | 0.425 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
