# Wide-angle lens, 6 elements, 1.88 mm, f/2.05

- lens: US10649179B2/embodiment-8
- source: US10649179B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.88
- f_number: 2.05
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.88 mm at f/2.05, with a half field of 60 degrees.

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
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.476 | 0.27 | 1.515 / 56.5 | element 1, asphere |
| 2 | 1.169 | 0.194 | air | asphere |
| 3 | 1.147 | 0.439 | 1.594 / 30.6 | element 2, asphere |
| 4 | 2.817 | 0.434 | air | asphere |
| 5 | infinity | -0.023 | air | stop |
| 6 | 4.101 | 0.461 | 1.545 / 56.1 | element 3, asphere |
| 7 | -3.285 | 0.122 | air | asphere |
| 8 | 7.441 | 0.516 | 1.545 / 56.1 | element 4, asphere |
| 9 | -1.753 | 0.513 | air | asphere |
| 10 | -0.416 | 0.27 | 1.66 / 20.4 | element 5, asphere |
| 11 | -0.791 | 0.03 | air | asphere |
| 12 | 0.857 | 0.777 | 1.545 / 56.1 | element 6, asphere |
| 13 | 2.498 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 8.5285E-02 | -3.4356E-02 | 1.0315E-02 | -1.7161E-03 | 1.3478E-04 | 0 | 0 |
| 2 | -1.264 | -1.9304E-01 | 6.0825E-02 | 4.9625E-03 | -3.9752E-03 | 1.1003E-03 | 0 | 0 |
| 3 | -0.0080159 | -1.8637E-01 | -1.1823E-01 | 2.8365E-01 | -2.2452E-01 | 0 | 0 | 0 |
| 4 | 9 | 2.6401E-01 | -6.1124E-02 | 6.5121E-01 | 0 | 0 | 0 | 0 |
| 6 | -21.883 | 1.0061E-01 | 1.5096E-02 | -1.3154E-01 | 0 | 0 | 0 | 0 |
| 7 | 15.378 | -1.8186E-01 | 9.8873E-02 | -9.5487E-02 | 2.6658E-01 | 0 | 0 | 0 |
| 8 | -73.367 | -1.8761E-01 | -9.3138E-02 | 3.7932E-01 | -1.6983E+00 | 3.5907E+00 | -2.1278E+00 | 0 |
| 9 | -7.0948 | -2.4552E-01 | -6.2528E-02 | 1.2662E-01 | -2.9908E-01 | 5.0605E-01 | 0 | 0 |
| 10 | -3.1074 | -9.5066E-01 | 2.5406E+00 | -4.0713E+00 | 4.1646E+00 | -2.3664E+00 | 5.1631E-01 | 0 |
| 11 | -4.3393 | -5.2242E-01 | 1.1418E+00 | -9.5468E-01 | 4.1119E-01 | -8.9487E-02 | 6.2496E-03 | 4.2209E-04 |
| 12 | -7.946 | -4.5292E-03 | -1.1352E-03 | 1.2702E-03 | -3.8439E-03 | 1.5957E-03 | -2.4469E-04 | 1.3086E-05 |
| 13 | -1.6994 | -1.001E-01 | 7.182E-02 | -3.3321E-02 | 8.5617E-03 | -1.2525E-03 | 9.5527E-05 | -2.9035E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.88 | mm | 0.00752 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.85 | mm | 0.0148 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.42 | mm | 0.0274 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.66 | mm | 0.0213 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.86 | mm | 0.0149 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.05 | mm | 0.0164 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
