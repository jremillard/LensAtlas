# Miniature camera lens, 5 elements, 6.31 mm, f/2.82

- lens: US9880373B2/embodiment-4
- source: US9880373B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.31
- f_number: 2.82
- half_field_deg: 25.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 6.31 mm at f/2.82, with a half field of 25.1 degrees.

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
- Half field: 25.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5 | air | stop |
| 2 | 1.457 | 0.764 | 1.544 / 56 | element 1, asphere |
| 3 | 12.08 | 0.323 | air | asphere |
| 4 | -5.548 | 0.342 | 1.66 / 20.4 | element 2, asphere |
| 5 | -19.196 | 0.181 | air | asphere |
| 6 | -5.796 | 0.32 | 1.66 / 20.4 | element 3, asphere |
| 7 | 160.862 | 1.42 | air | asphere |
| 8 | -3.796 | 0.33 | 1.544 / 56 | element 4, asphere |
| 9 | 7.266 | 0.273 | air | asphere |
| 10 | 13.503 | 0.817 | 1.66 / 20.4 | element 5, asphere |
| 11 | -34.443 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.317 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.3082 | 5.1169E-02 | 2.3679E-02 | -3.3515E-02 | 3.8104E-02 | -1.6171E-02 | 0 | 0 |
| 3 | -41.469 | 4.5971E-02 | -5.9938E-02 | 5.6887E-02 | -5.8829E-02 | 2.2436E-02 | 0 | 0 |
| 4 | -89.388 | 5.8127E-02 | -2.2682E-01 | 3.6281E-01 | -4.9663E-01 | 4.5413E-01 | -1.7317E-01 | 0 |
| 5 | -89.916 | 1.2807E-01 | -5.0291E-01 | 5.2973E-01 | -3.5753E-01 | 2.0641E-01 | -9.6E-02 | 0 |
| 6 | -88.473 | 8.5893E-02 | -3.8081E-01 | 1.2617E-01 | 4.3029E-01 | -8.3436E-01 | 3.7764E-01 | 0 |
| 7 | -1 | 1.7623E-01 | -4.9364E-02 | -7.8056E-02 | 2.7341E-01 | -2.5243E-01 | 6.8824E-02 | 0 |
| 8 | -24.268 | -1.9803E-02 | -2.87E-02 | 2.5751E-02 | -8.3224E-03 | 1.4313E-03 | -1.3235E-04 | 5.1319E-06 |
| 9 | -89.11 | 5.8357E-02 | -7.335E-02 | 3.7245E-02 | -1.1808E-02 | 2.2929E-03 | -2.4566E-04 | 1.086E-05 |
| 10 | -1 | -3.2357E-02 | 3.5309E-02 | -2.7997E-02 | 8.9661E-03 | -1.4005E-03 | 1.0984E-04 | -3.6485E-06 |
| 11 | -87.813 | -6.9236E-02 | 4.0441E-02 | -1.8995E-02 | 4.5302E-03 | -6.2819E-04 | 5.5255E-05 | -2.3065E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.31 | mm | 0.0252 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.94 | mm | 0.0955 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.47 | mm | 0.0678 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.54 | mm | 0.0363 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 14.8 | mm | 0.118 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
