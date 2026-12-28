# Camera lens, 4 elements, 6.53 mm, f/1.8

- lens: US10295799B2/example-9
- source: US10295799B2
- example: Example 9, TABLE-US-00017 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.53
- f_number: 1.8
- half_field_deg: 25.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD. from the patent "Imaging lens and
imaging apparatus". It has 4 elements and 5 aspheric surfaces. The focal length is 6.53 mm at f/1.8,
with a half field of 25.1 degrees.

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
- Half field: 25.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.9457 | 2.6 | 1.90366 / 31.31 | element 1 |
| 2 | infinity | 0.45 | air |  |
| 3 | -4.9267 | 0.8 | 1.6336 / 23.61 | element 2, asphere |
| 4 | 9.5363 | 0.3 | air | asphere |
| 5 | infinity | 0.7 | air | stop |
| 6 | -4.0654 | 1.2667 | 1.53114 / 55.44 | element 3, asphere |
| 7 | -3.6033 | 0.1 | air | asphere |
| 8 | 2.6831 | 3 | 1.53114 / 55.44 | element 4, asphere |
| 9 | 10 | 1.2 | air |  |
| 10 | infinity | 1 | 1.5168 / 64.2 |  |
| 11 | infinity | 1.4702 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 2.2741981E-03 | 1.3529127E-03 | 1.8968717E-03 | -2.9727994E-04 | -8.6087094E-05 | -1.1924552E-05 | 0 |
| 4 | -1 | 2.0452221E-02 | -5.7388605E-02 | 1.0663396E-01 | -1.075043E-01 | 5.882293E-02 | -1.2859451E-02 | 0 |
| 6 | -1 | -1.0901124E-02 | 6.9415689E-02 | -1.4828762E-01 | 1.4113558E-01 | -6.4229675E-02 | 8.8255463E-03 | 5.7107579E-04 |
| 7 | -1 | -7.6815244E-02 | 7.2239633E-02 | -5.0261871E-02 | 2.599657E-02 | -1.3259914E-02 | 3.245469E-03 | 7.5417663E-05 |
| 8 | 0.1600226 | -6.4725637E-02 | 3.5467204E-02 | -3.6237705E-03 | -9.4296304E-03 | 2.6495263E-03 | 1.9101706E-04 | 4.3314449E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 5.52439E-04 | 2.5426469E-04 | -2.8465455E-06 | -4.5501371E-05 | -4.2558509E-05 | -4.0366128E-05 | 1.9250941E-07 |
| 7 | 3.992836E-05 | 1.0810583E-06 | -9.0473242E-06 | -7.0787836E-06 | -4.0568879E-06 | -1.2023945E-06 | -5.9597771E-07 |
| 8 | -9.695134E-06 | -3.0659033E-05 | 0 | 0 | 0 | 0 | 0 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 6 | -3.1548545E-06 | 8.3160674E-06 | 4.1153418E-06 | -3.0135856E-06 |
| 7 | 2.8799753E-07 | -1.5798352E-09 | 1.1330945E-07 | -2.6400901E-08 |
| 8 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.53 | mm | 0.0261 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
