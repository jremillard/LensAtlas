# Miniature camera lens, 5 elements, 3.66 mm, f/2.42

- lens: US9244256B2/embodiment-1
- source: US9244256B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.66
- f_number: 2.42
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 3.66 mm at f/2.42, with a half field of 39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.507 | 0.341 | 1.544 / 55.9 | element 1, asphere |
| 2 | -6.965 | -0.05 | air | asphere |
| 3 | infinity | 0.121 | air | stop |
| 4 | 1.964 | 0.28 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.523 | 0.321 | air | asphere |
| 6 | 23.88 | 0.643 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.985 | 0.609 | air | asphere |
| 8 | -0.522 | 0.38 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.953 | 0.05 | air | asphere |
| 10 | 1.574 | 1.309 | 1.535 / 55.7 | element 5, asphere |
| 11 | 7.239 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.429 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.1524 | -1.3467E-02 | 4.3101E-02 | -4.3185E-01 | 1.0149E+00 | -1.4081E+00 | 1.0455E+00 | -3.4628E-01 |
| 2 | 8.5779 | -3.852E-02 | 8.8298E-02 | -3.1456E-01 | 3.4948E-01 | -2.7336E-01 | 1.5965E-01 | -7.2472E-02 |
| 4 | -28.393 | 2.1285E-01 | -8.5325E-01 | 2.0688E+00 | -3.5806E+00 | 3.8362E+00 | -2.4556E+00 | 7.1244E-01 |
| 5 | -5.1953 | -1.011E-01 | 5.4508E-02 | -3.174E-02 | -1.9497E-01 | 3.6094E-01 | -3.4603E-01 | 1.3726E-01 |
| 6 | 36.454 | -1.189E-01 | 1.0149E-01 | -5.5312E-01 | 1.1908E+00 | -1.4428E+00 | 8.7709E-01 | -1.9522E-01 |
| 7 | -5.9877 | -1.9062E-01 | 1.12417E-01 | -2.7884E-01 | 3.1504E-01 | -1.3004E-01 | -5.1702E-02 | 4.2528E-02 |
| 8 | -1.6142 | 1.7147E-01 | -6.5728E-01 | 1.1997E+00 | -1.2222E+00 | 7.5747E-01 | -2.97E-01 | 5.9987E-02 |
| 9 | -1.5546 | 1.3199E-01 | -2.7376E-01 | 3.3988E-01 | -2.0814E-01 | 6.1378E-02 | -7.0059E-03 | 2.2584E-04 |
| 10 | -1.7722 | -1.8411E-01 | 1.311E-01 | -8.4571E-02 | 3.8484E-02 | -1.1414E-02 | 1.9097E-03 | -1.3222E-04 |
| 11 | -90 | 3.9435E-02 | -4.4486E-02 | 1.9939E-02 | -5.6401E-03 | 9.6859E-04 | -9.3191E-05 | 3.8984E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66 | mm | 0.0146 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.24 | mm | 0.0499 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.11 | mm | 0.113 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.74 | mm | 0.0219 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.48 | mm | 0.0278 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
