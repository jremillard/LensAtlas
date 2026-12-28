# Wide-angle lens, 6 elements, 1.5 mm, f/1.98

- lens: US10509202B2/embodiment-8
- source: US10509202B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.5
- f_number: 1.98
- half_field_deg: 64
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.5 mm at f/1.98, with a half field of 64 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 64.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.806 | 1.471 | 1.607 / 56.7 | element 1, asphere |
| 2 | 2.932 | 0.712 | air | asphere |
| 3 | 5.02 | 0.517 | 1.544 / 56 | element 2, asphere |
| 4 | 1.48 | 0.783 | air | asphere |
| 5 | 2.011 | 0.431 | 1.671 / 19.5 | element 3, asphere |
| 6 | 5.478 | 0.877 | air | asphere |
| 7 | -1.527 | 0.633 | 1.544 / 56 | element 4, asphere |
| 8 | -2.16 | -0.019 | air | asphere |
| 9 | infinity | 0.075 | air | stop |
| 10 | 2.72 | 1.534 | 1.671 / 19.5 | element 5, asphere |
| 11 | -3.047 | 1.119 | air | asphere |
| 12 | 5.82 | 1.598 | 1.671 / 19.5 | element 6, asphere |
| 13 | 7.585 | 0.226 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.094 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.8142 | -7.0921E-04 | 8.8944E-06 | -3.0221E-07 | 2.0391E-08 | 0 | 0 | 0 |
| 2 | 0.29772 | 9.9314E-04 | -2.1242E-03 | 2.8068E-04 | -3.0217E-05 | 0 | 0 | 0 |
| 3 | -27.744 | -4.9385E-03 | 8.7794E-03 | -1.6035E-03 | 6.5224E-05 | 3.1672E-05 | -3.6622E-06 | 0 |
| 4 | -1.9408 | -7.2223E-02 | 5.5965E-02 | -2.737E-02 | 9.6452E-03 | -1.8771E-03 | 1.3944E-04 | 0 |
| 5 | -6.2092 | 3.8561E-03 | -2.3498E-02 | -1.757E-02 | 1.822E-02 | -4.7517E-03 | 4.0357E-04 | 0 |
| 6 | -82.518 | 1.9473E-02 | -3.8274E-02 | 1.0491E-02 | 2.5282E-03 | -5.6042E-04 | 0 | 0 |
| 7 | -0.25383 | 1.0855E-01 | -9.1646E-02 | 1.2056E-01 | -1.6117E-01 | 1.4644E-01 | -5.6428E-02 | 0 |
| 8 | -2.2452 | -3.3454E-02 | 2.2953E-01 | -9.3949E-01 | 1.7917E+00 | -1.6053E+00 | 5.3992E-01 | 0 |
| 10 | -2.794 | -3.3328E-02 | 1.0818E-02 | 8.0372E-03 | -3.1242E-02 | 3.3092E-02 | -1.3084E-02 | 0 |
| 11 | -0.80774 | -1.5394E-02 | 3.5547E-03 | -1.104E-03 | -5.0075E-04 | 6.4075E-04 | -1.4679E-04 | 0 |
| 12 | -40.019 | -2.5578E-02 | -5.2362E-03 | 5.1572E-03 | -5.09E-03 | 1.5989E-03 | -1.0638E-04 | -1.2182E-05 |
| 13 | 5.9489 | -1.2848E-02 | -6.373E-02 | 6.0188E-02 | -3.1373E-02 | 8.873E-03 | -1.2984E-03 | 7.8309E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.5 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.46 | mm | 0.0517 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.07 | mm | 0.0326 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.51 | mm | 0.0361 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.78 | mm | 0.118 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.4 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 27.35 | mm | 0.219 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
