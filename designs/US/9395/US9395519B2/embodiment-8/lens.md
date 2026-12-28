# Miniature camera lens, 6 elements, 3.75 mm, f/2.06

- lens: US9395519B2/embodiment-8
- source: US9395519B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.75
- f_number: 2.06
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 3.75 mm at f/2.06, with a half field of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.236 | air | stop |
| 2 | 1.636 | 0.356 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.223 | 0.144 | air | asphere |
| 4 | 3.768 | 0.578 | 1.544 / 55.9 | element 2, asphere |
| 5 | -6.106 | 0.05 | air | asphere |
| 6 | -8.507 | 0.25 | 1.639 / 23.5 | element 3, asphere |
| 7 | 5.136 | 0.381 | air | asphere |
| 8 | -67.955 | 0.304 | 1.639 / 23.5 | element 4, asphere |
| 9 | 101.17 | 0.323 | air | asphere |
| 10 | 2.943 | 0.425 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.382 | 0.095 | air | asphere |
| 12 | -2.067 | 0.4 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.323 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.383 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.1022 | -3.3271E-02 | -1.0104E-02 | -1.6348E-02 | 0 | 0 | 0 | 0 |
| 3 | 8.4654 | -1.2468E-01 | 2.4856E-03 | -4.6428E-02 | 4.0385E-02 | 0 | 0 | 0 |
| 4 | -90 | 8.9236E-02 | -3.9396E-01 | 6.1178E-01 | -5.4721E-01 | 2.1381E-01 | 0 | 0 |
| 5 | -19.183 | -3.364E-01 | 3.4291E-01 | -2.9587E-01 | 1.3032E-01 | -2.3333E-02 | 0 | 0 |
| 6 | 25.246 | -2.9575E-01 | 4.4375E-01 | -5.1248E-01 | 4.0005E-01 | -1.1132E-01 | 0 | 0 |
| 7 | -90 | 2.663E-02 | 6.4214E-02 | -1.9209E-01 | 1.7422E-01 | -4.8291E-02 | 0 | 0 |
| 8 | 90 | -1.9175E-01 | 1.8507E-01 | -1.0489E-01 | -8.7397E-02 | 3.2644E-02 | 0 | 0 |
| 9 | -41.439 | -3.4861E-01 | 3.5023E-01 | -3.5701E-01 | 3.7095E-01 | -3.135E-01 | 1.1318E-01 | 0 |
| 10 | -68.931 | 5.5318E-02 | -1.8699E-01 | 8.6065E-02 | 9.5899E-03 | -6.8885E-02 | 2.6564E-02 | 0 |
| 11 | -6.8621 | 1.8592E-01 | 2.4604E-02 | -1.9576E-01 | 1.2586E-01 | -3.9562E-02 | 7.4733E-03 | -7.0271E-04 |
| 12 | -0.11737 | 5.3952E-02 | 3.5706E-02 | -3.5899E-02 | 1.3782E-02 | -2.3748E-03 | 1.5733E-04 | 0 |
| 13 | -10.202 | -1.0746E-01 | 7.7066E-02 | -5.1118E-02 | 2.095E-02 | -4.9039E-03 | 5.9808E-04 | -2.9555E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.75 | mm | 0.015 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.66 | mm | 0.0453 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.37 | mm | 0.035 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.98 | mm | 0.0398 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -63.57 | mm | 0.509 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.79 | mm | 0.0143 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.42 | mm | 0.0114 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
