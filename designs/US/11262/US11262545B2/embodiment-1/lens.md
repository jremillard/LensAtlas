# Telephoto lens, 6 elements, 14.44 mm, f/3.46

- lens: US11262545B2/embodiment-1
- source: US11262545B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.44
- f_number: 3.46
- half_field_deg: 9.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 14.44 mm at f/3.46, with a half field of 9.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.85 | air |  |
| 2 | 3.195 | 2.1 | 1.534 / 55.9 | element 1, asphere |
| 3 | 32.92 | 0.153 | air | asphere |
| 4 | 9.758 | 0.358 | 1.603 / 28.5 | element 2, asphere |
| 5 | 2.64 | 0.111 | air | asphere |
| 6 | 4.536 | 0.98 | 1.507 / 70.5 | element 3, asphere |
| 7 | 44.039 | 0.119 | air | asphere |
| 8 | infinity | 0.135 | air | stop |
| 9 | 18.901 | 0.65 | 1.559 / 40.4 | element 4, asphere |
| 10 | 4.83 | 0.562 | air | asphere |
| 11 | -6.408 | 0.497 | 1.669 / 19.5 | element 5, asphere |
| 12 | -4.065 | 0.335 | air | asphere |
| 13 | -11.272 | 0.3 | 1.566 / 37.4 | element 6, asphere |
| 14 | 80.984 | 0.64 | air | asphere |
| 15 | infinity | 5 | 1.517 / 64.2 |  |
| 16 | infinity | 2.586 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.53188 | -9.6604E-04 | -3.1751E-04 | 5.5435E-05 | -1.3662E-05 | 8.5264E-07 | 0 | 0 |
| 3 | -74.29 | 1.1076E-02 | -2.8334E-03 | 1.6634E-03 | -5.3488E-04 | 8.5104E-05 | 0 | 0 |
| 4 | 24.608 | -3.9567E-02 | 1.913E-02 | -7.8227E-03 | 1.7144E-03 | -1.859E-04 | 0 | 0 |
| 5 | 1.0849 | -6.2616E-02 | 2.7676E-02 | -1.3196E-02 | 3.467E-03 | -5.4201E-04 | 0 | 0 |
| 6 | 0 | 4.8597E-04 | -1.6663E-04 | 9.9594E-05 | 3.6552E-05 | 1.9341E-05 | 0 | 0 |
| 7 | 0 | -5.8478E-04 | -2.9268E-04 | 5.8847E-05 | 1.0462E-05 | 4.0491E-05 | 0 | 0 |
| 9 | -1 | -5.0381E-03 | 1.0616E-02 | -9.4659E-04 | -1.0483E-03 | 1.7176E-04 | 0 | 0 |
| 10 | 8.6917 | -3.8097E-03 | -2.1148E-03 | 6.1215E-03 | -3.0049E-03 | -4.1248E-04 | 0 | 0 |
| 11 | 15.869 | 2.8832E-02 | -5.5559E-02 | 4.3359E-02 | -1.907E-02 | 3.659E-03 | -1.5165E-04 | 0 |
| 12 | -1 | 4.1931E-02 | -7.936E-02 | 6.0985E-02 | -2.5458E-02 | 4.5678E-03 | -1.0791E-04 | 0 |
| 13 | 15.052 | -1.1723E-02 | -7.4196E-02 | 6.8926E-02 | -2.9681E-02 | 5.1464E-03 | -3.8408E-04 | 6.9239E-05 |
| 14 | -1 | -4.4287E-02 | -1.7083E-02 | 1.803E-02 | -4.2875E-03 | -2.1643E-03 | 1.1888E-03 | -1.5832E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.44 | mm | 0.0578 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.47 | mm | 0.0518 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.12 | mm | 0.049 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.9 | mm | 0.0792 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.81 | mm | 0.0945 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 15.32 | mm | 0.123 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -17.46 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
