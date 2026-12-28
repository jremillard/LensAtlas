# Miniature camera lens, 5 elements, 3.5 mm, f/2

- lens: US8947790B2/embodiment-8
- source: US8947790B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- f_number: 2
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.5 mm at f/2, with a half field of 40
degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.288 | air | stop |
| 2 | 1.503 | 0.402 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.608 | 0.13 | air | asphere |
| 4 | 2.041 | 0.241 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.154 | 0.45 | air | asphere |
| 6 | -5.425 | 0.37 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.858 | 0.55 | air | asphere |
| 8 | -34.039 | 0.335 | 1.614 / 25.6 | element 4, asphere |
| 9 | 15.875 | 0.115 | air | asphere |
| 10 | 1.58 | 0.806 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.248 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.285 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.043274 | -2.0343E-02 | 1.0873E-01 | -2.1607E-01 | 3.288E-01 | -2.2744E-01 | 2.397E-02 | 5.6346E-02 |
| 3 | -19.814 | -3.3188E-02 | -1.5106E-01 | 7.2642E-01 | -1.3745E+00 | 1.2733E+00 | -4.3679E-01 | 2.9635E-04 |
| 4 | -0.73261 | -2.7565E-01 | -1.001E-01 | 6.7924E-01 | -1.1167E+00 | 1.0051E+00 | -3.836E-01 | -2.4039E-02 |
| 5 | -2.2559 | -1.2137E-01 | -9.2568E-02 | 2.9793E-01 | -1.723E-02 | -2.9019E-01 | 2.1726E-01 | -1.7098E-10 |
| 6 | -14.007 | -1.0482E-01 | -2.1701E-01 | -2.0038E-01 | 2.0858E+00 | -5.0415E+00 | 5.2714E+00 | -1.913E+00 |
| 7 | -3.6637 | -9.4905E-02 | -7.3743E-02 | -5.8281E-01 | 1.9119E+00 | -2.6606E+00 | 1.7493E+00 | -4.0712E-01 |
| 8 | -30 | 3.4597E-01 | -6.0658E-01 | 5.7503E-01 | -3.9187E-01 | 1.5651E-01 | -3.0552E-02 | 1.9696E-03 |
| 9 | -30 | 1.5307E-01 | -1.7931E-01 | 9.0775E-02 | -3.8196E-02 | 1.2246E-02 | -2.165E-03 | 1.4997E-04 |
| 10 | -2.9153 | -3.3573E-01 | 2.0217E-01 | -7.2026E-02 | 1.6714E-02 | -2.431E-03 | 1.9964E-04 | -7.0633E-06 |
| 11 | -3.6926 | -1.501E-01 | 8.5286E-02 | -3.8385E-02 | 1.1312E-02 | -1.9639E-03 | 1.7937E-04 | -6.6242E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.77 | mm | 0.0462 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 33.13 | mm | 0.265 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.56 | mm | 0.0845 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -17.58 | mm | 0.141 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -75.92 | mm | 0.607 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
