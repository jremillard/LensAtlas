# Miniature camera lens, 5 elements, 3.7 mm, f/2.35

- lens: US9151931B1/embodiment-8
- source: US9151931B1
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 2.35
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 3.7 mm at f/2.35, with a half field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.97 | 0.408 | 1.535 / 55.7 | element 1, asphere |
| 2 | -7.917 | -0.046 | air | asphere |
| 3 | infinity | 0.156 | air | stop |
| 4 | 5.829 | 0.267 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.93 | 0.603 | air | asphere |
| 6 | 188.386 | 0.561 | 1.535 / 55.7 | element 3, asphere |
| 7 | -26.953 | 0.318 | air | asphere |
| 8 | 1.87 | 0.518 | 1.544 / 55.9 | element 4, asphere |
| 9 | 95.651 | 0.64 | air | asphere |
| 10 | -2.316 | 0.3 | 1.535 / 55.7 | element 5, asphere |
| 11 | 6.331 | 0.3 | air | asphere |
| 12 | infinity | 0.175 | 1.517 / 64.2 |  |
| 13 | infinity | 0.376 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0316 | -3.9343E-02 | 1.7385E-01 | -9.0515E-01 | 2.5398E+00 | -4.5346E+00 | 4.2615E+00 | -1.68E+00 |
| 2 | -1 | -1.0419E-04 | -6.4773E-02 | 7.1221E-02 | -1.3759E-01 | -8.675E-02 | 1.2564E-01 | 5.0635E-03 |
| 4 | -1 | 1.7293E-04 | -1.8857E-02 | 1.1784E-01 | -3.2119E-01 | 1.6744E-01 | 2.0728E-01 | -1.5123E-01 |
| 5 | -1.8704 | -2.2609E-02 | 3.5183E-01 | -1.1159E+00 | 1.8444E+00 | -1.4337E+00 | 2.4869E-01 | 1.707E-01 |
| 6 | -1 | -8.0419E-02 | 1.0124E-01 | -1.5709E-01 | 1.8883E-01 | -1.1282E-01 | 3.3104E-02 | -3.6611E-03 |
| 7 | -1 | -2.6917E-01 | 1.981E-01 | -1.8583E-01 | 1.2896E-01 | -5.2334E-02 | 1.5181E-02 | -2.0442E-03 |
| 8 | -7.1093 | -1.0254E-01 | 1.398E-01 | -1.8631E-01 | 1.3775E-01 | -7.1449E-02 | 2.0669E-02 | -2.3174E-03 |
| 9 | 3.8766 | -6.9935E-02 | 1.5166E-01 | -1.3029E-01 | 6.5421E-02 | -2.1196E-02 | 3.7656E-03 | -2.7214E-04 |
| 10 | 0.34465 | -2.2277E-01 | 2.5995E-01 | -1.5439E-01 | 8.6344E-02 | -3.3936E-02 | 6.9354E-03 | -5.5309E-04 |
| 11 | -7.3762 | -1.0057E-01 | 5.2951E-02 | -1.8926E-02 | 4.406E-03 | -6.6907E-04 | 5.9706E-05 | -2.4728E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.99 | mm | 0.0239 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.64 | mm | 0.0371 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 44.11 | mm | 0.353 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.5 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.13 | mm | 0.025 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
