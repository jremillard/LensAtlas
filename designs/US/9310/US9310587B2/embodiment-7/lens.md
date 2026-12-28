# Miniature camera lens, 5 elements, 3.32 mm, f/2.5

- lens: US9310587B2/embodiment-7
- source: US9310587B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.32
- f_number: 2.5
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.32 mm at f/2.5, with a half field of 41.4 degrees.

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
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.06 | air | stop |
| 2 | -62.5 | 0.488 | 1.535 / 56.3 | element 1, asphere |
| 3 | -1.299 | 0.129 | air | asphere |
| 4 | 6.986 | 0.19 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.673 | 0.285 | air | asphere |
| 6 | -17.749 | 0.521 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.553 | 0.445 | air | asphere |
| 8 | -0.819 | 0.3 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.947 | 0.094 | air | asphere |
| 10 | 0.954 | 0.56 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.923 | 0.8 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.762 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1 | -1.5337E-01 | -8.5482E-02 | -8.0446E-02 | -4.7284E-02 | -2.4943E-02 | -7.2963E-02 | -1.7997E-01 |
| 3 | -8.9271 | -2.1541E-01 | -8.4831E-02 | 1.4595E-01 | -2.0255E-01 | -3.0737E-01 | 8.6609E-01 | -5.784E-01 |
| 4 | -30 | 2.0004E-01 | -6.4269E-01 | 1.0102E+00 | -1.2664E+00 | 1.1034E+00 | -5.1044E-01 | 8.3011E-02 |
| 5 | -9.7711 | 8.2815E-02 | -1.1085E-01 | -4.7754E-03 | -1.2335E-02 | 1.0903E-01 | -9.8784E-02 | 2.6846E-02 |
| 6 | 5 | -1.0337E-01 | 1.8312E-01 | -2.4493E-01 | 3.8288E-01 | -4.0292E-01 | 2.1077E-01 | -4.0865E-02 |
| 7 | 6.9576 | -4.8542E-02 | 1.1025E-01 | -1.6923E-01 | 9.7321E-02 | -2.0069E-02 | -6.436E-03 | 4.3233E-03 |
| 8 | -3.0062 | 3.3744E-01 | -4.6245E-01 | 5.2033E-01 | -4.301E-01 | 2.2436E-01 | -6.6665E-02 | 8.6938E-03 |
| 9 | -1.4154 | 2.2405E-01 | -1.8438E-01 | 1.4812E-01 | -6.9064E-02 | 1.86E-02 | -2.3544E-03 | 8.3553E-05 |
| 10 | -2.7163 | -1.028E-01 | 2.8994E-02 | -2.0735E-02 | 1.2194E-02 | -4.2675E-03 | 7.9242E-04 | -5.8693E-05 |
| 11 | -2.821 | -6.2627E-02 | 2.7808E-03 | 3.8755E-03 | -1.5893E-03 | 2.6678E-04 | -2.0661E-05 | 5.6292E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.32 | mm | 0.0133 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.48 | mm | 0.0198 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.49 | mm | 0.0279 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.1 | mm | 0.0888 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -65.86 | mm | 0.527 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.72 | mm | 0.0778 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated -63.9323): weak meniscus (R -0.819/-0.947); the
  rounded table values give -63.93 against -65.86.
