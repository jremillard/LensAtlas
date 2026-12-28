# Miniature camera lens, 5 elements, 3.74 mm, f/1.8

- lens: US10852514B2/embodiment-10
- source: US10852514B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.74
- f_number: 1.8
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.74 mm at f/1.8, with a half field of 40.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 450 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.369 | air | stop |
| 2 | 1.617 | 0.71 | 1.56 / 58 | element 1, asphere |
| 3 | 7.97 | 0.083 | air | asphere |
| 4 | 13.306 | 0.19 | 1.68 / 18.4 | element 2, asphere |
| 5 | 4.415 | 0.177 | air | asphere |
| 6 | infinity | 0.165 | air |  |
| 7 | infinity | 0.518 | 1.56 / 58 | element 3, asphere |
| 8 | infinity | 0.255 | air | asphere |
| 9 | -130.538 | 0.668 | 1.56 / 58 | element 4, asphere |
| 10 | -2.19 | 0.887 | air | asphere |
| 11 | -2.488 | 0.491 | 1.56 / 58 | element 5, asphere |
| 12 | 3.032 | 0.2 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.191 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.69616 | -1.9078E-02 | -2.9282E-02 | 5.8479E-02 | -1.2389E-01 | 1.0518E-01 | -4.2398E-02 | 0 |
| 3 | 34.917 | -1.1717E-01 | 5.6148E-02 | 2.3711E-01 | -5.9676E-01 | 5.1402E-01 | -1.6482E-01 | 0 |
| 4 | 22.215 | -1.688E-01 | 3.4103E-01 | -1.6431E-02 | -5.9497E-01 | 7.1485E-01 | -2.6695E-01 | 0 |
| 5 | -6.8458 | -6.8543E-02 | 2.8502E-01 | -9.1783E-02 | -1.9824E-01 | 5.4416E-02 | 3.3371E-01 | -2.2108E-01 |
| 7 | 0 | -1.4152E-01 | -5.7444E-03 | 7.2345E-02 | -2.4549E-01 | 2.7955E-01 | -2.3143E-01 | 9.1596E-02 |
| 8 | 0 | -1.2019E-01 | -2.2827E-01 | 6.9411E-01 | -1.3141E+00 | 1.3773E+00 | -7.5478E-01 | 1.6976E-01 |
| 9 | 60 | -7.0037E-02 | -1.0636E-01 | 7.3456E-02 | 6.0668E-02 | -3.2099E-01 | 4.6266E-01 | -3.0441E-01 |
| 10 | -8.1229 | -6.7513E-02 | -1.0053E-01 | 3.3493E-01 | -5.2542E-01 | 4.698E-01 | -2.3881E-01 | 6.8623E-02 |
| 11 | -0.97374 | -1.5269E-01 | 7.4803E-02 | -4.5197E-03 | -8.447E-03 | 4.6878E-03 | -1.2923E-03 | 2.0036E-04 |
| 12 | -0.094579 | -1.5607E-01 | 8.3411E-02 | -3.8499E-02 | 1.3222E-02 | -3.1476E-03 | 4.8844E-04 | -4.658E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 9.3847E-02 | -1.0913E-02 |
| 10 | -1.0425E-02 | 6.5249E-04 |
| 11 | -1.6464E-05 | 5.5682E-07 |
| 12 | 2.4704E-06 | -5.5817E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.48 | mm | 0.0278 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.8 | mm | 0.0784 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.97 | mm | 0.0318 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.36 | mm | 0.0189 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: focal lengths of the
  elements, which surfaces belong to an element.
- Lens 3 is an aspheric plate-like element with flat base radii.
