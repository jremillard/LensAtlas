# Miniature camera lens, 6 elements, 3.96 mm, f/2.44

- lens: US11841550B2/embodiment-3
- source: US11841550B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.96
- f_number: 2.44
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.96 mm at f/2.44, with a half field of 30.5 degrees.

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
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.175 | air | stop |
| 2 | -1.871 | 0.359 | 1.669 / 19.5 | element 1, asphere |
| 3 | -2.254 | 0.033 | air | asphere |
| 4 | -21.112 | 0.808 | 1.544 / 56 | element 2, asphere |
| 5 | -2.182 | 0.093 | air | asphere |
| 6 | infinity | 3 | 1.517 / 64.2 |  |
| 7 | infinity | 0.093 | air |  |
| 8 | -11.106 | 0.229 | 1.679 / 18.4 | element 3, asphere |
| 9 | 5.823 | 0.251 | air | asphere |
| 10 | 33.423 | 1.099 | 1.544 / 56 | element 4, asphere |
| 11 | -2.406 | 0.035 | air | asphere |
| 12 | infinity | 0 | air |  |
| 13 | 7.003 | 0.572 | 1.529 / 45.4 | element 5, asphere |
| 14 | 6.406 | 0.049 | air | asphere |
| 15 | 1.122 | 0.415 | 1.544 / 56 | element 6, asphere |
| 16 | 0.898 | 0.75 | air | asphere |
| 17 | infinity | 0.21 | 1.517 / 64.2 |  |
| 18 | infinity | 0.193 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.8625 | 5.2662E-02 | -3.5147E-01 | 1.239E+00 | -2.318E+00 | 2.2471E+00 | -8.7675E-01 | 0 |
| 3 | -2.9236 | 1.1749E-02 | -1.7501E-02 | -7.1655E-02 | 4.2201E-01 | -5.6964E-01 | 2.5473E-01 | 0 |
| 4 | -15.219 | -4.3865E-02 | -1.017E-01 | 1.8958E-01 | -9.5213E-02 | -7.9106E-02 | 6.3192E-02 | 0 |
| 5 | 1.5673 | -1.3186E-02 | 2.339E-02 | -4.4292E-02 | 4.9984E-02 | -2.8195E-02 | 6.1319E-03 | 0 |
| 8 | -48.609 | -1.2248E-02 | 3.5292E-02 | -1.5759E-02 | 3.4061E-03 | -3.3242E-04 | 7.963E-06 | 0 |
| 9 | 2.5244 | -5.4202E-03 | 8.1373E-04 | 1.1452E-02 | -6.7095E-03 | 1.5381E-03 | -1.3337E-04 | 0 |
| 10 | -1 | 5.5139E-02 | -7.518E-02 | 5.0484E-02 | -1.6518E-02 | 2.7576E-03 | -1.8917E-04 | 0 |
| 11 | -1.2647 | 3.2134E-02 | -3.0073E-02 | 1.4294E-02 | -2.8103E-03 | 2.1815E-04 | 3.0817E-06 | 0 |
| 13 | -0.00057981 | 2.7267E-02 | -1.5135E-02 | 1.2549E-02 | -5.9933E-03 | 1.2665E-03 | -1.0001E-04 | 0 |
| 14 | -14.833 | -2.2195E-02 | 4.7035E-02 | -2.424E-02 | 5.9197E-03 | -8.2902E-04 | 5.2622E-05 | 0 |
| 15 | -3.1852 | 4.6513E-02 | -1.0862E-01 | 3.4908E-02 | 3.6228E-03 | -4.2085E-03 | 8.2082E-04 | -5.1276E-05 |
| 16 | -1.97 | 4.1464E-02 | -1.413E-01 | 8.8351E-02 | -2.9061E-02 | 5.6303E-03 | -6.1558E-04 | 2.9378E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.96 | mm | 0.0158 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -26.38 | mm | 0.211 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.41 | mm | 0.0353 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.59 | mm | 0.0447 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.17 | mm | 0.0334 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -212.69 | mm | 1.7 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -23.69 | mm | 0.19 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
