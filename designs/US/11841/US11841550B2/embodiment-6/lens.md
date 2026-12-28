# Miniature camera lens, 6 elements, 4.06 mm, f/2.5

- lens: US11841550B2/embodiment-6
- source: US11841550B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.06
- f_number: 2.5
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.06 mm at f/2.5, with a half field of 30.5 degrees.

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
| 1 | infinity | 0.165 | air | stop |
| 2 | -2.024 | 0.357 | 1.7 / 17.5 | element 1, asphere |
| 3 | -2.152 | 0.051 | air | asphere |
| 4 | -7.852 | 0.721 | 1.544 / 56 | element 2, asphere |
| 5 | -2.142 | 0.08 | air | asphere |
| 6 | infinity | 3 | 1.534 / 55.9 |  |
| 7 | infinity | 0.05 | air |  |
| 8 | -19.859 | 0.2 | 1.679 / 18.4 | element 3, asphere |
| 9 | 4.5 | 0.277 | air | asphere |
| 10 | 104.209 | 0.986 | 1.544 / 56 | element 4, asphere |
| 11 | -2.14 | 0.1 | air | asphere |
| 12 | infinity | 0 | air |  |
| 13 | 10.718 | 0.579 | 1.529 / 45.4 | element 5, asphere |
| 14 | 16.986 | 0.135 | air | asphere |
| 15 | 1.371 | 0.46 | 1.544 / 56 | element 6, asphere |
| 16 | 0.948 | 0.68 | air | asphere |
| 17 | infinity | 0.21 | 1.517 / 64.2 |  |
| 18 | infinity | 0.335 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.8307 | 4.4755E-02 | -2.4693E-01 | 7.3128E-01 | -1.1551E+00 | 9.6924E-01 | -3.2587E-01 | 0 |
| 3 | -3.3359 | 1.336E-01 | -5.7725E-01 | 1.3293E+00 | -1.5896E+00 | 9.7947E-01 | -2.2762E-01 | 0 |
| 4 | -15.226 | 8.4074E-02 | -5.9118E-01 | 1.3047E+00 | -1.6177E+00 | 1.0871E+00 | -3.4544E-01 | 3.7669E-02 |
| 5 | 1.476 | -3.4266E-03 | -1.8199E-02 | 3.6072E-02 | -3.9157E-02 | 2.1783E-02 | -4.828E-03 | 0 |
| 8 | -15.471 | 1.2952E-02 | 2.9056E-03 | -5.4367E-05 | -1.258E-04 | -1.5262E-05 | 5.2688E-06 | 0 |
| 9 | 0.43683 | 3.1549E-03 | 1.8713E-03 | 3.08E-04 | -6.5478E-06 | -2.2422E-05 | -6.2325E-06 | 0 |
| 10 | -1 | 1.4065E-02 | -8.6089E-03 | 1.3304E-02 | -6.6997E-03 | 1.6359E-03 | -1.5989E-04 | 0 |
| 11 | -2.2739 | 1.3511E-02 | -2.6163E-02 | 3.4392E-02 | -1.8534E-02 | 4.9971E-03 | -6.3376E-04 | 2.9025E-05 |
| 13 | 5.6664 | 3.4747E-02 | -2.5041E-02 | 3.2311E-02 | -2.0026E-02 | 6.0394E-03 | -8.8281E-04 | 4.9545E-05 |
| 14 | 34.943 | -8.6796E-03 | 1.5329E-02 | 9.3891E-04 | -7.0454E-03 | 3.1692E-03 | -5.6188E-04 | 3.5917E-05 |
| 15 | -4.4462 | 5.506E-03 | -7.9252E-02 | 3.8754E-02 | -7.4597E-03 | 1.8086E-04 | 1.2307E-04 | -1.1325E-05 |
| 16 | -2.7333 | 5.4802E-02 | -1.4182E-01 | 9.0088E-02 | -2.9456E-02 | 5.4225E-03 | -5.456E-04 | 2.3736E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.06 | mm | 0.0162 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 329.22 | mm | 2.63 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.18 | mm | 0.0414 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.38 | mm | 0.043 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.87 | mm | 0.031 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 53.19 | mm | 0.426 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.15 | mm | 0.0732 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
