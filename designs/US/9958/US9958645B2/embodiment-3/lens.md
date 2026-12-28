# Miniature camera lens, 6 elements, 4.46 mm, f/2.25

- lens: US9958645B2/embodiment-3
- source: US9958645B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.46
- f_number: 2.25
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.46 mm at f/2.25, with a half field of 40.5 degrees.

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
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.347 | air | stop |
| 2 | 1.507 | 0.591 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.372 | 0.08 | air | asphere |
| 4 | 8.293 | 0.21 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.753 | 0.263 | air | asphere |
| 6 | 4.32 | 0.356 | 1.544 / 55.9 | element 3, asphere |
| 7 | 12.146 | 0.423 | air | asphere |
| 8 | -2.554 | 0.35 | 1.639 / 23.5 | element 4, asphere |
| 9 | -2.998 | 0.175 | air | asphere |
| 10 | 3.563 | 0.352 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.9 | 0.347 | air | asphere |
| 12 | 3.671 | 0.769 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.988 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.395 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.27965 | 1.4242E-02 | -5.3536E-02 | 2.5431E-01 | -5.3554E-01 | 5.3484E-01 | -2.1537E-01 | 0 |
| 3 | -87.105 | -1.9051E-01 | 5.3763E-01 | -8.8598E-01 | 1.0339E+00 | -8.0227E-01 | 2.4811E-01 | 0 |
| 4 | -52.562 | -3.9458E-01 | 1.3071E+00 | -2.3096E+00 | 2.7662E+00 | -2.0252E+00 | 6.3538E-01 | 0 |
| 5 | -18.564 | -1.6024E-01 | 7.8615E-01 | -1.2397E+00 | 1.2933E+00 | -7.6914E-01 | 2.2149E-01 | 0 |
| 6 | -70.348 | -2.9428E-02 | -1.679E-01 | 5.8091E-01 | -9.7426E-01 | 8.1724E-01 | -2.4175E-01 | 0 |
| 7 | 4.3154 | -7.4295E-02 | 9.0661E-02 | -2.9079E-01 | 5.9338E-01 | -6.5192E-01 | 3.4797E-01 | -5.8205E-02 |
| 8 | 1.7878 | -6.8666E-03 | 7.9803E-02 | -1.6716E-01 | 2.2559E-01 | -1.5376E-01 | 3.547E-02 | 0 |
| 9 | -5.1109 | -3.7404E-02 | -4.405E-02 | 8.4526E-02 | -4.4972E-02 | 1.046E-02 | -1.0893E-03 | 0 |
| 10 | -21.244 | 9.7859E-02 | -2.4488E-01 | 1.9756E-01 | -9.4145E-02 | 2.1918E-02 | -1.8599E-03 | 0 |
| 11 | -32.495 | 8.4751E-02 | -1.6373E-01 | 1.0495E-01 | -4.006E-02 | 7.8258E-03 | -5.8641E-04 | 0 |
| 12 | -1.103 | -2.0039E-01 | 5.9626E-02 | -1.214E-02 | 2.8E-03 | -5.1121E-04 | 4.9985E-05 | -1.9212E-06 |
| 13 | -1.0468 | -1.7482E-01 | 7.0439E-02 | -2.4761E-02 | 6.0807E-03 | -9.0281E-04 | 7.0868E-05 | -2.2352E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.46 | mm | 0.0178 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.36 | mm | 0.0269 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.55 | mm | 0.0524 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.13 | mm | 0.097 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -39 | mm | 0.312 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 55.47 | mm | 0.444 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.49 | mm | 0.0759 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
