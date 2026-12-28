# Miniature camera lens, 6 elements, 5.39 mm, f/2.4

- lens: US9857559B2/embodiment-9
- source: US9857559B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.39
- f_number: 2.4
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 5.39 mm at f/2.4, with a half field of 20 degrees.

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
- Half field: 20.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.573 | 0.701 | 1.544 / 55.9 | element 1, asphere |
| 2 | 14.442 | 0.03 | air | asphere |
| 3 | infinity | 0.035 | air | stop |
| 4 | 20.523 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.801 | 0.205 | air | asphere |
| 6 | 4.656 | 0.627 | 1.544 / 55.9 | element 3, asphere |
| 7 | 10.2 | 0.369 | air | asphere |
| 8 | -2.203 | 0.312 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.056 | 0.02 | air | asphere |
| 10 | 3.015 | 0.423 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.193 | 1.342 | air | asphere |
| 12 | -3.362 | 0.335 | 1.544 / 55.9 | element 6, asphere |
| 13 | -13.323 | 0.3 | air | asphere |
| 14 | infinity | 0.248 | 1.517 / 64.2 |  |
| 15 | infinity | 0.284 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.15938 | -3.0064E-03 | -1.1847E-02 | 4.3493E-02 | -8.7587E-02 | 7.9586E-02 | -3.1141E-02 |
| 2 | -1 | -8.5161E-02 | 1.3785E-01 | -5.1007E-02 | -1.6474E-01 | 1.8818E-01 | -6.0328E-02 |
| 4 | 50 | -1.834E-01 | 3.5461E-01 | -2.9619E-01 | -3.0832E-03 | 1.6181E-01 | -6.3255E-02 |
| 5 | -17.368 | -8.173E-02 | 2.0355E-01 | -2.0253E-01 | 7.5013E-02 | 4.1353E-02 | 4.8036E-03 |
| 6 | -1 | -1.3796E-01 | 2.2564E-02 | -3.6063E-02 | 3.9396E-02 | -1.5963E-02 | 2.3924E-02 |
| 7 | -17.905 | -5.6314E-02 | -5.6031E-02 | 2.5376E-02 | 6.839E-03 | -1.9731E-02 | 7.9007E-03 |
| 8 | -0.057047 | 2.065E-01 | -4.3862E-01 | 4.4203E-01 | -3.7871E-01 | 1.2956E-01 | -1.6345E-02 |
| 9 | 0.22861 | 1.2002E-01 | -1.7839E-01 | 1.3955E-01 | -9.1401E-02 | 2.1203E-02 | 4.2147E-04 |
| 10 | -29.176 | -2.0159E-01 | 7.2189E-02 | -3.558E-02 | 2.6949E-02 | -1.7776E-03 | -8.0824E-03 |
| 11 | -16.78 | -9.6619E-02 | 1.5125E-02 | 2.5022E-02 | -1.5739E-02 | 6.5065E-03 | -1.4646E-03 |
| 12 | -2.17 | -8.6852E-02 | 7.0946E-03 | -5.4877E-03 | 2.8245E-04 | 4.5206E-04 | 4.2584E-05 |
| 13 | 47.066 | -6.936E-02 | 6.957E-03 | -2.7817E-03 | 4.0376E-04 | 6.1874E-05 | -3.0979E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.39 | mm | 0.0216 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.18 | mm | 0.0254 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.1 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.14 | mm | 0.121 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 26.29 | mm | 0.21 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18.06 | mm | 0.144 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.36 | mm | 0.0669 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
