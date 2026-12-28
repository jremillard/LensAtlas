# Miniature camera lens, 6 elements, 3.69 mm, f/2.25

- lens: US10073249B2/embodiment-12
- source: US10073249B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.69
- f_number: 2.25
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.69 mm at f/2.25, with a half field of 38.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.597 | 0.449 | 1.64 / 23.3 | element 1, asphere |
| 2 | 2.714 | 0.1 | air | asphere |
| 3 | infinity | 0.029 | air | stop |
| 4 | 1.9 | 0.616 | 1.544 / 55.9 | element 2, asphere |
| 5 | 23.088 | 0.153 | air | asphere |
| 6 | 1.983 | 0.213 | 1.64 / 23.3 | element 3, asphere |
| 7 | 2.084 | 0.68 | air | asphere |
| 8 | 12.498 | 0.45 | 1.544 / 55.9 | element 4, asphere |
| 9 | 19.231 | 0.214 | air | asphere |
| 10 | 8.377 | 0.735 | 1.64 / 23.3 | element 5, asphere |
| 11 | -1.223 | 0.122 | air | asphere |
| 12 | -8.294 | 0.344 | 1.64 / 23.3 | element 6, asphere |
| 13 | 0.982 | 0.55 | air | asphere |
| 14 | infinity | 0.195 | 1.517 / 64.2 |  |
| 15 | infinity | 0.398 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -15.304 | -2.6308E-02 | -3.7242E-04 | 4.4041E-03 | 6.8321E-04 | -7.543E-04 | 0 | 0 |
| 2 | -6.6318 | -5.6497E-02 | -2.8739E-03 | 3.0564E-02 | -5.8183E-03 | -4.0024E-03 | 0 | 0 |
| 4 | -1.6852 | -1.9313E-02 | -7.6546E-03 | -7.4821E-04 | -5.8926E-04 | -2.5146E-04 | -6.2893E-03 | 0 |
| 5 | -30 | -1.0363E-01 | 6.5679E-02 | -1.028E-01 | 3.8713E-02 | 1.0061E-02 | -1.1098E-02 | 0 |
| 6 | -1.8831 | -1.9177E-01 | 7.5881E-03 | -6.1294E-02 | 5.5757E-02 | 2.1093E-03 | -4.9023E-03 | 0 |
| 7 | -3.2577 | -9.1807E-02 | -6.4161E-02 | 2.6505E-02 | 3.3994E-02 | -2.2445E-02 | 4.3913E-03 | 0 |
| 8 | 19.446 | -2.316E-02 | -2.2396E-02 | 3.0031E-02 | -2.5402E-02 | 2.2745E-04 | 6.3339E-03 | -1.4175E-03 |
| 9 | -30 | -1.2021E-01 | 8.3615E-03 | 1.1464E-02 | -1.5147E-02 | 3.6357E-03 | 9.9384E-04 | 0 |
| 10 | -18.74 | -7.945E-02 | -2.2903E-02 | 6.0398E-02 | -6.1923E-02 | 2.5556E-02 | -2.8326E-03 | -4.5197E-04 |
| 11 | -8.5467 | -6.8306E-02 | 8.2573E-02 | -5.2199E-02 | 2.1977E-02 | -5.3073E-03 | 6.3643E-04 | -2.9927E-05 |
| 12 | -24.745 | -1.856E-01 | 1.2646E-01 | -6.7787E-02 | 2.6838E-02 | -5.9334E-03 | 6.3013E-04 | -2.5128E-05 |
| 13 | -6.9875 | -9.8455E-02 | 5.2774E-02 | -2.1198E-02 | 5.467E-03 | -8.7101E-04 | 7.6494E-05 | -2.7817E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.69 | mm | 0.0148 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.41 | mm | 0.0913 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.77 | mm | 0.0302 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 35.14 | mm | 0.281 | printed | TABLE-US-00033 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 64.09 | mm | 0.513 | printed | TABLE-US-00033 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.72 | mm | 0.0138 | printed | TABLE-US-00033 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.35 | mm | 0.0108 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
