# Miniature camera lens, 7 elements, 3.75 mm, f/1.47

- lens: US10627600B2/embodiment-1
- source: US10627600B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.75
- f_number: 1.47
- half_field_deg: 40.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
image capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 3.75 mm at f/1.47, with a half field of 40.3 degrees.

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
- Half field: 40.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.741 | 0.362 | 1.545 / 56.1 | element 1, asphere |
| 2 | 4.311 | 0.07 | air | asphere |
| 3 | infinity | 0.084 | air | stop |
| 4 | 5.839 | 0.719 | 1.486 / 85.2 | element 2, asphere |
| 5 | -2.833 | 0.02 | air | asphere |
| 6 | 3.076 | 0.254 | 1.66 / 20.4 | element 3, asphere |
| 7 | 1.802 | 0.633 | air | asphere |
| 8 | 12.523 | 0.225 | 1.688 / 18.7 | element 4, asphere |
| 9 | 5.368 | 0.104 | air | asphere |
| 10 | -5.416 | 0.546 | 1.529 / 45.4 | element 5, asphere |
| 11 | -1.409 | 0.049 | air | asphere |
| 12 | 4.602 | 0.479 | 1.544 / 56 | element 6, asphere |
| 13 | 3.712 | 0.529 | air | asphere |
| 14 | 5.553 | 0.322 | 1.544 / 56 | element 7, asphere |
| 15 | 1.452 | 0.5 | air | asphere |
| 16 | infinity | 0.11 | 1.517 / 64.2 |  |
| 17 | infinity | 0.212 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.3278 | -3.8604E-02 | -8.0354E-03 | -3.4423E-02 | 2.3233E-02 | -4.0382E-03 | 0 | 0 |
| 2 | -38.81 | -2.1847E-02 | -1.1098E-01 | 8.8827E-02 | -2.9004E-02 | 3.8656E-03 | 0 | 0 |
| 4 | 16.168 | -3.1467E-02 | -6.0814E-02 | 7.0796E-02 | -2.315E-02 | -6.0942E-04 | 0 | 0 |
| 5 | -27.797 | -4.3293E-02 | -2.6689E-03 | 6.767E-03 | -5.9985E-03 | 9.9107E-04 | 0 | 0 |
| 6 | 2.4691 | -1.0342E-01 | 3.2631E-02 | -4.8915E-02 | 2.5898E-02 | -3.4889E-03 | 0 | 0 |
| 7 | 0.12641 | -1.9748E-01 | 1.6885E-01 | -1.8543E-01 | 1.1047E-01 | -3.4933E-02 | 4.2679E-03 | 0 |
| 8 | 55.419 | -1.5907E-01 | 3.1393E-02 | 4.9024E-03 | 1.0769E-03 | -1.8482E-02 | 6.7911E-03 | 0 |
| 9 | 2.287 | -2.5336E-01 | 2.1069E-01 | -1.4249E-01 | 5.1277E-02 | -1.1942E-02 | 1.9445E-03 | 0 |
| 10 | 0.60392 | -1.8813E-01 | 4.7539E-01 | -5.2214E-01 | 3.1408E-01 | -1.0462E-01 | 1.7978E-02 | -1.2341E-03 |
| 11 | -1.0242 | 9.2434E-02 | -3.1967E-02 | -5.718E-03 | 2.5503E-03 | 7.2462E-03 | -3.9775E-03 | 5.9268E-04 |
| 12 | -49.926 | 1.9557E-01 | -2.5622E-01 | 1.6825E-01 | -7.7761E-02 | 2.4105E-02 | -4.6799E-03 | 4.1772E-04 |
| 13 | 1.286 | 3.4753E-02 | -7.9605E-02 | 3.316E-02 | -6.9439E-03 | 3.6855E-04 | 1.0422E-04 | -1.3103E-05 |
| 14 | -0.62566 | -2.0527E-01 | 2.8546E-02 | 2.1677E-02 | -9.829E-03 | 1.7746E-03 | -1.5507E-04 | 5.4001E-06 |
| 15 | -4.8175 | -1.2623E-01 | 4.3883E-02 | -8.5332E-03 | 1.1235E-03 | -1.1137E-04 | 7.4025E-06 | -2.2458E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.75 | mm | 0.015 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.77 | mm | 0.102 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.04 | mm | 0.0323 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.16 | mm | 0.0573 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.84 | mm | 0.111 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.44 | mm | 0.0275 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -43.56 | mm | 0.348 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.72 | mm | 0.0298 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
