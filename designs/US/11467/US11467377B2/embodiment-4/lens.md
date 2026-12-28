# Miniature camera lens, 4 elements, 1.21 mm, f/1.8

- lens: US11467377B2/embodiment-4
- source: US11467377B2
- example: Embodiment 4, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.21
- f_number: 1.8
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.21 mm at
f/1.8, with a half field of 40 degrees.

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
- Half field: 39.9959 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.067 | air | stop |
| 2 | 0.784336281 | 0.247 | 1.535 / 56.27 | element 1, asphere |
| 3 | -393.9262737 | 0.025 | air | asphere |
| 4 | infinity | 0.117 | air |  |
| 5 | -1.101407874 | 0.263 | 1.535 / 56.27 | element 2, asphere |
| 6 | -0.399426327 | 0.068 | air | asphere |
| 7 | -0.23133124 | 0.17 | 1.642 / 22.46 | element 3, asphere |
| 8 | -0.347009161 | 0.025 | air | asphere |
| 9 | 0.498327622 | 0.17 | 1.642 / 22.46 | element 4, asphere |
| 10 | 0.389238689 | 0.175 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.13 |  |
| 12 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.020827 | 5.627056E-02 | 5.057071E+00 | -2.014915E+02 | 3.840518E+03 | -4.289195E+04 | 2.546353E+05 | -6.403435E+05 |
| 3 | -0.000003038257 | -5.697717E-01 | 8.5115E+00 | -2.838089E+02 | 3.991369E+03 | -3.514359E+04 | 1.673683E+05 | -3.92076E+05 |
| 5 | -17.03173 | -2.752503E+00 | 1.335006E+01 | -3.158938E+02 | 5.422582E+03 | -6.95513E+04 | 4.700972E+05 | -1.429321E+06 |
| 6 | -1.800217 | 3.705009E+00 | -4.848739E+01 | 4.481381E+00 | 4.724044E+03 | -4.455505E+04 | 1.748318E+05 | -2.666417E+05 |
| 7 | -2.803791 | 7.040642E+00 | -2.032034E+02 | 2.379889E+03 | -1.550812E+04 | 6.358438E+04 | -1.500607E+05 | 1.502723E+05 |
| 8 | -0.8721218 | 8.194044E+00 | -1.293267E+02 | 1.29422E+03 | -8.096744E+03 | 3.313582E+04 | -7.948195E+04 | 8.738322E+04 |
| 9 | -13.27939 | 2.247202E+00 | -1.576761E+02 | 2.092105E+03 | -1.495706E+04 | 6.122017E+04 | -1.350593E+05 | 1.237298E+05 |
| 10 | -2.656881 | -7.433225E+00 | 4.487536E+01 | -1.766633E+02 | 4.017896E+02 | -4.61422E+02 | 1.239455E+02 | 1.227822E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2105 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.46 | mm | 0.0117 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.033 | mm | 0.00826 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.537 | mm | 0.0203 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.086 | mm | 0.0567 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
