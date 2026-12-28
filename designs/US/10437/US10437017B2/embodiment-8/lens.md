# Miniature camera lens, 6 elements, 4.99 mm, f/2.66

- lens: US10437017B2/embodiment-8
- source: US10437017B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.99
- f_number: 2.66
- half_field_deg: 30.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
system, image capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces. The
focal length is 4.99 mm at f/2.66, with a half field of 30.1 degrees.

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
- Half field: 30.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.345 | air | stop |
| 2 | 1.445 | 1.01 | 1.534 / 55.9 | element 1, asphere |
| 3 | -8.763 | 0.01 | 1.485 / 53.2 | element 2, asphere |
| 4 | -8.763 | 0.23 | 1.584 / 28.2 | element 3, asphere |
| 5 | 2.931 | 0.414 | air | asphere |
| 6 | -4.61 | 0.393 | 1.671 / 19.5 | element 4, asphere |
| 7 | -5.031 | 0.59 | air | asphere |
| 8 | 2.865 | 0.456 | 1.511 / 56.8 | element 5, asphere |
| 9 | 1.927 | 0.33 | air | asphere |
| 10 | 8.944 | 0.915 | 1.566 / 37.6 | element 6, asphere |
| 11 | 5.865 | 0.3 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.338 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.32633 | 1.1595E-02 | 1.8786E-02 | -1.4645E-02 | 1.328E-02 | -1.2572E-03 | 0 | 0 |
| 3 | 77.81 | -1.3867E-01 | 5.5822E-01 | -8.4258E-01 | 7.0409E-01 | -2.3855E-01 | 0 | 0 |
| 4 | 77.81 | -1.3867E-01 | 5.5822E-01 | -8.4258E-01 | 7.0409E-01 | -2.3855E-01 | 0 | 0 |
| 5 | -3.1686 | 5.9982E-04 | 2.8889E-01 | -9.4797E-01 | 2.0198E+00 | -2.1965E+00 | 1.006E+00 | 0 |
| 6 | -36.826 | -1.9614E-01 | 1.477E-01 | -3.0739E-01 | 5.4767E-01 | -4.7872E-01 | 1.4821E-01 | 0 |
| 7 | 16.879 | -1.3974E-01 | 1.9681E-01 | -2.9839E-01 | 4.044E-01 | -2.5432E-01 | 6.799E-02 | 0 |
| 8 | 0.65571 | -2.6208E-01 | 1.1002E-01 | -8.9646E-02 | 6.6852E-02 | -2.577E-02 | 4.9899E-03 | -4.0103E-04 |
| 9 | -9.4698 | -1.1483E-01 | 1.0689E-02 | 6.1318E-03 | -4.663E-03 | 2.2593E-03 | -5.6223E-04 | 5.0458E-05 |
| 10 | 15.003 | -1.2369E-01 | 4.8155E-02 | -1.315E-02 | 2.4441E-03 | -2.0712E-04 | -1.093E-05 | 2.2871E-06 |
| 11 | 0.18188 | -8.1893E-02 | 1.7395E-02 | 2.9944E-03 | -2.8515E-03 | 7.0637E-04 | -8.0471E-05 | 3.6547E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.99 | mm | 0.02 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.41 | mm | 0.0193 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.73 | mm | 0.0298 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -131.11 | mm | 1.05 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -13.78 | mm | 0.11 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -33.69 | mm | 0.27 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
