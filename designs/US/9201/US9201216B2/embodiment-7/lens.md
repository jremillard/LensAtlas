# Miniature camera lens, 6 elements, 4.7 mm, f/2.7

- lens: US9201216B2/embodiment-7
- source: US9201216B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: 2.7
- half_field_deg: 34.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.7 mm at f/2.7, with a half field of 34.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.084 | 0.411 | 1.535 / 55.7 | element 1, asphere |
| 2 | 1.686 | 0.067 | air | asphere |
| 3 | 1.592 | 0.452 | 1.544 / 55.9 | element 2, asphere |
| 4 | -16.021 | -0.01 | air | asphere |
| 5 | infinity | 0.06 | air | stop |
| 6 | 7.759 | 0.377 | 1.639 / 23.5 | element 3, asphere |
| 7 | 2.776 | 0.42 | air | asphere |
| 8 | -31.936 | 0.506 | 1.544 / 55.9 | element 4, asphere |
| 9 | -114.169 | 0.384 | air | asphere |
| 10 | -6.178 | 0.374 | 1.639 / 23.5 | element 5, asphere |
| 11 | -5.808 | 0.135 | air | asphere |
| 12 | 2.093 | 0.79 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.568 | 0.5 | air | asphere |
| 14 | infinity | 0.165 | 1.517 / 64.2 |  |
| 15 | infinity | 0.82 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.1145 | -3.7167E-02 | 8.3642E-03 | -3.3719E-02 | 2.8105E-02 | -8.042E-03 | -6.1212E-04 | 0 |
| 2 | -3.5628 | -8.5356E-02 | -4.2018E-02 | 6.3907E-02 | 1.7479E-02 | -1.3598E-02 | -1.2695E-02 | 0 |
| 3 | -2.0635 | -4.2914E-02 | -2.2409E-03 | 3.0791E-02 | 2.3053E-02 | 1.0001E-02 | -8.1027E-03 | 0 |
| 4 | 10.175 | -3.3575E-02 | 8.6693E-02 | -1.7313E-01 | 1.1305E-01 | 7.3364E-02 | -5.5484E-02 | 0 |
| 6 | 17.133 | -7.4024E-02 | 9.3178E-02 | -1.1151E-01 | -8.8224E-02 | 3.4129E-01 | -2.123E-01 | 0 |
| 7 | -13.18 | 3.7735E-02 | 1.9491E-02 | -1.2417E-01 | 2.5485E-01 | -2.7488E-01 | 1.2231E-01 | 0 |
| 8 | -53.312 | -4.4613E-02 | -3.3446E-02 | 1.4163E-01 | -1.7925E-01 | 2.0693E-02 | 1.1497E-01 | -7.2897E-02 |
| 9 | -10.765 | -2.8018E-02 | -7.1253E-02 | 1.4059E-01 | -1.3084E-01 | 6.6507E-02 | -1.3704E-02 | 0 |
| 10 | -1.9273 | 1.409E-01 | -3.0997E-01 | 4.3693E-01 | -5.5508E-01 | 4.4014E-01 | -1.8921E-01 | 3.2986E-02 |
| 11 | -1 | -8.296E-02 | 2.2145E-01 | -3.2253E-01 | 2.3357E-01 | -9.3945E-02 | 1.9522E-02 | -1.5741E-03 |
| 12 | -26.866 | -1.4181E-01 | 4.1901E-02 | -4.0994E-03 | -6.5174E-05 | 3.3178E-05 | -1.2589E-06 | 0 |
| 13 | -7.5011 | -6.8494E-02 | 1.7058E-02 | -2.754E-03 | 1.6847E-04 | 3.0197E-06 | -4.4099E-07 | -2.2145E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -25.84 | mm | 0.207 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.69 | mm | 0.0215 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.97 | mm | 0.0558 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -81.66 | mm | 0.653 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 108.79 | mm | 0.87 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -24.55 | mm | 0.196 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
