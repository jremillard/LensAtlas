# Miniature camera lens, 6 elements, 4.581 mm, f/1.6

- lens: US9482847B1/embodiment-5
- source: US9482847B1
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.581
- f_number: 1.6
- half_field_deg: 40.01
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.581 mm at
f/1.6, with a half field of 40.01 degrees.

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
- Half field: 40.0102 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.081 | air | stop |
| 2 | 3.499376378 | 0.444 | 1.565 / 58 | element 1, asphere |
| 3 | 4.757120049 | 0.168 | air | asphere |
| 4 | 2.623658293 | 0.382 | 1.565 / 58 | element 2, asphere |
| 5 | 4.389772121 | 0.745 | air | asphere |
| 6 | -2.564491183 | 0.2 | 1.65 / 21.4 | element 3, asphere |
| 7 | -7.158178111 | 0.109 | air | asphere |
| 8 | 5.473933456 | 2.037 | 1.565 / 58 | element 4, asphere |
| 9 | -5.489489464 | 0.552 | air | asphere |
| 10 | 4.901329793 | 0.6 | 1.565 / 58 | element 5, asphere |
| 11 | -2.2449013 | 0.387 | air | asphere |
| 12 | -6.445227323 | 0.329 | 1.565 / 54.5 | element 6, asphere |
| 13 | 1.584949414 | 0.8 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.13 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -9.113506 | 2.484823E-02 | 1.785829E-03 | -2.121721E-03 | 9.888503E-04 | 0 | 0 |
| 3 | -47.61575 | -1.352229E-02 | 1.017461E-02 | -4.104217E-03 | 1.292678E-03 | 0 | 0 |
| 4 | -10.08016 | -2.715606E-02 | -1.057994E-02 | 1.706788E-03 | 1.05359E-04 | 0 | 0 |
| 5 | -1.779355 | -4.099484E-02 | -1.426677E-02 | 3.130747E-03 | -1.899803E-04 | 0 | 0 |
| 6 | 1.374078 | 2.918247E-02 | -1.140996E-02 | 3.955878E-04 | 6.913888E-04 | 0 | 0 |
| 7 | 4.19442 | 4.107079E-03 | 8.473168E-04 | -3.69577E-04 | -8.118599E-05 | 0 | 0 |
| 8 | -48.78171 | -1.593733E-03 | -8.583683E-04 | 1.140457E-04 | -6.095099E-05 | 0 | 0 |
| 9 | 2.437829 | -2.399365E-02 | 1.512214E-03 | 2.334632E-04 | -4.269855E-05 | 0 | 0 |
| 10 | -4.851063 | -2.030353E-02 | -1.180703E-03 | 7.928203E-05 | 4.69609E-06 | -1.521401E-06 | -1.92662E-07 |
| 11 | -9.407283 | 4.673111E-03 | -4.890927E-04 | -5.233743E-05 | -3.6365E-06 | 1.194311E-07 | 9.812453E-08 |
| 12 | 0.2671189 | 8.915345E-04 | 4.430363E-04 | -4.885985E-06 | -1.037807E-06 | -2.60696E-09 | -5.74474E-09 |
| 13 | -5.024131 | -7.749425E-03 | 3.203477E-04 | 5.861416E-06 | -1.875554E-06 | -2.20388E-08 | 2.00387E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.581 | mm | 0.0183 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 20.706 | mm | 0.166 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.67 | mm | 0.0854 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.204 | mm | 0.0496 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.184 | mm | 0.0415 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.802 | mm | 0.0224 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.211 | mm | 0.0177 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.0102 deg | 3.913 | mm | 0.0783 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, distance to the image, stop.
- The stop is the plane row 0.081 behind the first lens vertex; the label 'Ape. stop' is printed one
  group of rows too low. The last space is 0.383 plus the 0.017 printed at the image plane.
- **Doubtful value** `f_element3` (calculated -6.25522): printed focal lengths are at the 555 nm
  reference wavelength, the indices are d-line (-6.204 printed, -6.255 calculated).
