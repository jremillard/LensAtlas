# Miniature camera lens, 5 elements, 7.95 mm, f/2.8

- lens: US8542448B2/example-1
- source: US8542448B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.95
- f_number: 2.8
- half_field_deg: 37.635
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens, imaging apparatus and
portable terminal device". It has 5 elements and 10 aspheric surfaces. The focal length is 7.95 mm
at f/2.8.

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
- Half field: 37.635 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 4.4215 | 0.8769 | 1.68986 / 53.2 | element 1, asphere |
| 3 | -104.213 | 0.3314 | air | asphere |
| 4 | -10.7061 | 0.65 | 1.63171 / 23.3 | element 2, asphere |
| 5 | 10.4605 | 0.4948 | air | asphere |
| 6 | 4.9474 | 0.7153 | 1.68986 / 53.2 | element 3, asphere |
| 7 | 6.895 | 1.4944 | air | asphere |
| 8 | -35.6161 | 1.4569 | 1.53112 / 55.4 | element 4, asphere |
| 9 | -1.6266 | 0.1 | air | asphere |
| 10 | 74.9982 | 0.6783 | 1.50956 / 56.5 | element 5, asphere |
| 11 | 1.3907 | 1.321 | air | asphere |
| 12 | infinity | 0.3 | 1.51825 / 64.1 |  |
| 13 | infinity | 1.2337 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.0754717 | 1.1290395E-04 | -7.3269681E-03 | -3.6680888E-03 | 9.4906587E-03 | -1.003785E-02 | 2.0306165E-03 | 1.7848515E-03 |
| 3 | 19.770211 | 1.5728031E-03 | -1.2524534E-02 | 7.0770828E-03 | -2.3254781E-03 | 1.4642568E-03 | -9.1401689E-04 | -1.3511042E-03 |
| 4 | 13.666653 | 3.733909E-03 | -3.1624302E-03 | 1.0575882E-02 | 4.4986125E-04 | 4.845593E-03 | -5.774406E-03 | -7.6362498E-04 |
| 5 | 7.5841699 | 2.1654766E-03 | -2.1814879E-02 | 1.9479326E-02 | 3.5799863E-03 | -2.0625104E-03 | -2.2137855E-03 | 3.3697069E-04 |
| 6 | -16.961615 | -5.3528334E-03 | -1.1769306E-02 | -4.3858557E-04 | 2.4341782E-03 | 1.6051221E-03 | -1.614704E-03 | 7.6781501E-04 |
| 7 | -35.697777 | -1.9747895E-03 | -9.6581041E-03 | 2.5092606E-04 | -2.4043987E-05 | 1.7127007E-04 | 2.0050498E-04 | 7.6923123E-05 |
| 8 | 98.998776 | 2.5168453E-03 | -7.6949763E-03 | 6.276352E-03 | -1.4836789E-03 | -5.7172387E-04 | 9.1173148E-05 | 5.8509546E-05 |
| 9 | -6.0184699 | -1.8822518E-02 | 2.3627949E-03 | 1.885026E-03 | 4.3143776E-04 | -4.7058571E-04 | 8.0323321E-05 | -7.2832467E-06 |
| 10 | -100.9677 | -3.0297508E-02 | -6.576789E-03 | 2.0174633E-03 | -1.0761719E-04 | 8.9173214E-05 | 1.3881468E-05 | -9.1742084E-06 |
| 11 | -5.2350629 | -3.9204568E-02 | 4.4238412E-03 | -6.8582624E-04 | 1.031489E-03 | -5.0249936E-04 | 9.5536679E-05 | -6.7273505E-06 |

| surface | A10 |
|---|---|
| 2 | -8.7171784E-04 |
| 3 | 5.9710251E-04 |
| 4 | 1.0261615E-03 |
| 5 | 1.6334771E-04 |
| 6 | -1.746069E-04 |
| 7 | -3.6447859E-05 |
| 8 | -1.5806341E-05 |
| 9 | 1.0118146E-06 |
| 10 | 7.4271289E-07 |
| 11 | -4.1834894E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.95 | mm | 0.0318 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.17 | mm | 0.0494 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.28 | mm | 0.0662 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 22.08 | mm | 0.177 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.16 | mm | 0.0253 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
