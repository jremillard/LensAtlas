# Miniature camera lens, 3 elements, 3.042 mm, f/1

- lens: US10007087B2/embodiment-3
- source: US10007087B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.042
- f_number: 1
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 3.042 mm at
f/1, with a half field of 37.5 degrees.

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
- Half field: 37.4961 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.572235254 | 4.422 | 1.661 / 20.4 | element 1, asphere |
| 2 | 1.389780376 | 2.462 | air | asphere |
| 3 | infinity | 0.263 | air | stop |
| 4 | 5.854026839 | 2.18 | 1.565 / 58 | element 2, asphere |
| 5 | -3.669977056 | 1.627 | air | asphere |
| 6 | 3.24157329 | 2.704 | 1.565 / 58 | element 3, asphere |
| 7 | -4.387987585 | 0.45 | air | asphere |
| 8 | infinity | 0.85 | 1.517 / 64.13 |  |
| 9 | infinity | 0.276 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.14078 | 1.402777E-03 | 8.844244E-05 | -3.695863E-06 | 1.07347E-07 |
| 2 | -0.4163562 | 9.355906E-03 | 6.981563E-03 | -3.257234E-03 | 5.055913E-04 |
| 4 | 2.243458 | -6.718266E-03 | 3.472609E-04 | -1.634261E-06 | -2.329765E-06 |
| 5 | -0.9109933 | -6.110447E-03 | 4.811993E-04 | -4.461151E-05 | 5.917466E-06 |
| 6 | -0.6634212 | -3.53894E-03 | 6.276062E-04 | -1.772921E-05 | -1.470435E-06 |
| 7 | -14.35101 | 1.950009E-02 | -1.704415E-03 | 3.281701E-04 | -1.773856E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.04186 | mm | 0.0122 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.74 | mm | 0.0539 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.34 | mm | 0.0347 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.77 | mm | 0.0302 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.4961 deg | 2.5 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, distance to the image.
