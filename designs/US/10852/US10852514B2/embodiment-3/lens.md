# Miniature camera lens, 5 elements, 3.79 mm, f/2.1

- lens: US10852514B2/embodiment-3
- source: US10852514B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.79
- f_number: 2.1
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.79 mm at f/2.1, with a half field of 39.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 380 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.373 | air | stop |
| 2 | 1.308 | 0.579 | 1.545 / 56.1 | element 1, asphere |
| 3 | 5.582 | 0.116 | air | asphere |
| 4 | -13.996 | 0.208 | 1.669 / 19.4 | element 2, asphere |
| 5 | 7.016 | 0.142 | air | asphere |
| 6 | infinity | 0.157 | air |  |
| 7 | 239.814 | 0.385 | 1.566 / 37.4 | element 3, asphere |
| 8 | -11.293 | 0.527 | air | asphere |
| 9 | 7.076 | 0.319 | 1.544 / 56 | element 4, asphere |
| 10 | -8.415 | 0.913 | air | asphere |
| 11 | -1.303 | 0.352 | 1.534 / 55.9 | element 5, asphere |
| 12 | -28.6 | 0.1 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.133 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.73763 | 5.4928E-02 | -6.4897E-02 | 3.1493E-01 | -5.9475E-01 | 5.9482E-01 | -2.4995E-01 | 0 |
| 3 | 26.262 | -1.2662E-01 | 1.0901E-01 | -4.6662E-02 | -1.0554E-01 | 2.0253E-01 | -1.477E-01 | 0 |
| 4 | -97.707 | -1.4783E-01 | 4.3821E-01 | -1.9805E-01 | -4.9956E-01 | 8.8803E-01 | -4.2924E-01 | 0 |
| 5 | 49.939 | -9.5719E-02 | 6.2328E-01 | -1.0524E+00 | 1.6995E+00 | -1.9012E+00 | 1.1353E+00 | 0 |
| 7 | 0 | -2.7312E-01 | 3.1713E-01 | -9.8211E-01 | 1.8927E+00 | -2.3871E+00 | 1.2744E+00 | 0 |
| 8 | 20 | -2.2758E-01 | 6.3194E-02 | 7.3766E-02 | -6.2858E-01 | 1.2354E+00 | -1.1718E+00 | 4.5376E-01 |
| 9 | 0 | -1.1754E-01 | -1.8443E-01 | 4.8133E-01 | -1.0805E+00 | 1.5054E+00 | -1.3263E+00 | 7.034E-01 |
| 10 | -96.387 | -5.8974E-02 | -9.7472E-02 | 1.5515E-01 | -1.9813E-01 | 1.7175E-01 | -8.313E-02 | 2.1673E-02 |
| 11 | -1.0151 | -4.3418E-02 | -3.0267E-02 | 1.096E-01 | -7.8259E-02 | 2.9364E-02 | -6.5894E-03 | 8.8787E-04 |
| 12 | 89.368 | -5.2229E-02 | -2.8698E-02 | 5.5494E-02 | -3.5022E-02 | 1.2298E-02 | -2.6578E-03 | 3.5069E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | -2.0095E-01 | 2.3725E-02 |
| 10 | -2.8077E-03 | 1.3454E-04 |
| 11 | -6.6313E-05 | 2.1103E-06 |
| 12 | -2.5734E-05 | 7.9904E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.79 | mm | 0.0152 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.99 | mm | 0.0239 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.96 | mm | 0.0557 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.06 | mm | 0.152 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.12 | mm | 0.057 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.57 | mm | 0.0206 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
