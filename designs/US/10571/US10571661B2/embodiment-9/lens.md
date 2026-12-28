# Miniature camera lens, 8 elements, 3.86 mm, f/1.53

- lens: US10571661B2/embodiment-9
- source: US10571661B2
- example: Embodiment 9, TABLE-US-00040 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.86
- f_number: 1.53
- half_field_deg: 40.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
assembly, imaging apparatus and electronic device". It has 8 elements and 16 aspheric surfaces. The
focal length is 3.86 mm at f/1.53, with a half field of 40.9 degrees.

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
- Half field: 40.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.151 | 0.28 | 1.545 / 56 | element 1, asphere |
| 2 | 3.716 | 0.036 | air | asphere |
| 3 | 5.716 | 0.479 | 1.545 / 56 | element 2, asphere |
| 4 | -79.92 | -0.091 | air | asphere |
| 5 | infinity | 0.131 | air | stop |
| 6 | 2.789 | 0.23 | 1.671 / 19.5 | element 3, asphere |
| 7 | 1.963 | 0.239 | air | asphere |
| 8 | 3.469 | 0.416 | 1.544 / 56 | element 4, asphere |
| 9 | 9.24 | 0.008 | air | asphere |
| 10 | infinity | 0.294 | air |  |
| 11 | 289.494 | 0.3 | 1.671 / 19.5 | element 5, asphere |
| 12 | 10.084 | 0.131 | air | asphere |
| 13 | -4.209 | 0.412 | 1.544 / 56 | element 6, asphere |
| 14 | -1.436 | 0.025 | air | asphere |
| 15 | 3.218 | 0.311 | 1.671 / 19.5 | element 7, asphere |
| 16 | 2.28 | 0.468 | air | asphere |
| 17 | 1.955 | 0.3 | 1.544 / 56 | element 8, asphere |
| 18 | 1.089 | 0.4 | air | asphere |
| 19 | infinity | 0.21 | 1.544 / 56 |  |
| 20 | infinity | 0.464 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.89343 | 3.895E-04 | -6.2198E-02 | 7.4568E-02 | -6.845E-02 | 2.7613E-02 | -3.8984E-03 | 0 |
| 2 | -2.3345 | 1.0493E-01 | -3.2556E-01 | 2.9849E-01 | -1.2902E-01 | 2.2641E-02 | 0 | 0 |
| 3 | 4.5756 | 1.2733E-01 | -3.302E-01 | 3.0684E-01 | -1.3107E-01 | 2.2766E-02 | 0 | 0 |
| 4 | -90 | -7.9076E-02 | 7.5898E-02 | -6.2072E-02 | 2.5707E-02 | -4.0658E-03 | 0 | 0 |
| 6 | -40.185 | -1.0115E-02 | -1.0082E-01 | 2.2283E-01 | -2.097E-01 | 1.0351E-01 | -2.191E-02 | 0 |
| 7 | -12.107 | 1.609E-02 | -6.9715E-02 | 8.9668E-02 | -4.8533E-02 | 4.0565E-03 | 4.2449E-03 | 0 |
| 8 | -8.4956 | 1.0368E-02 | -5.3904E-02 | 7.2664E-02 | -9.311E-02 | 4.7107E-02 | -5.3997E-03 | 0 |
| 9 | 20.174 | -2.6874E-02 | -3.8909E-02 | 3.5918E-02 | -3.308E-02 | -9.8007E-03 | 1.0043E-02 | 0 |
| 11 | 42.796 | -1.9191E-01 | 2.2513E-01 | -6.726E-01 | 1.0847E+00 | -8.8028E-01 | 3.2943E-01 | -4.2575E-02 |
| 12 | 50.02 | -3.4442E-01 | 9.4401E-01 | -2.0258E+00 | 2.2812E+00 | -1.3709E+00 | 4.1296E-01 | -4.8647E-02 |
| 13 | 9.0278 | -3.0802E-01 | 1.6535E+00 | -3.2859E+00 | 3.3697E+00 | -1.9098E+00 | 5.6896E-01 | -7.0189E-02 |
| 14 | -1.2769 | 1.8294E-01 | -1.5725E-01 | 1.0542E-01 | -1.0842E-01 | 7.3005E-02 | -2.1593E-02 | 2.1925E-03 |
| 15 | -0.56433 | 2.3101E-01 | -6.2576E-01 | 7.3086E-01 | -5.936E-01 | 3.2195E-01 | -1.133E-01 | 2.3354E-02 |
| 16 | -8.3566 | 8.2653E-02 | -2.0036E-01 | 1.4729E-01 | -7.0438E-02 | 2.0545E-02 | -3.1913E-03 | 2.0176E-04 |
| 17 | -6.058 | -4.8461E-01 | 4.4529E-01 | -4.7691E-01 | 3.9168E-01 | -1.9931E-01 | 6.2121E-02 | -1.1651E-02 |
| 18 | -5.265 | -2.4576E-01 | 1.6291E-01 | -9.645E-02 | 4.3144E-02 | -1.2142E-02 | 1.9595E-03 | -1.5725E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | 0 | 0 |
| 14 | 0 | 0 |
| 15 | -2.0933E-03 | 0 |
| 16 | 0 | 0 |
| 17 | 1.21E-03 | -5.3445E-05 |
| 18 | 3.2002E-06 | 1.8901E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.86 | mm | 0.0154 | printed | TABLE-US-00040 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.82 | mm | 0.0706 | printed | TABLE-US-00040 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.81 | mm | 0.0785 | printed | TABLE-US-00040 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.13 | mm | 0.089 | printed | TABLE-US-00040 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.96 | mm | 0.0797 | printed | TABLE-US-00040 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.58 | mm | 0.125 | printed | TABLE-US-00040 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.81 | mm | 0.0305 | printed | TABLE-US-00040 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -13.45 | mm | 0.108 | printed | TABLE-US-00040 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -5.14 | mm | 0.0411 | printed | TABLE-US-00040 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
