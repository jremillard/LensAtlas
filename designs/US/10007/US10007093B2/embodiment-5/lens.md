# Miniature camera lens, 6 elements, 4.11 mm, f/2.2

- lens: US10007093B2/embodiment-5
- source: US10007093B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.11
- f_number: 2.2
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.11 mm at f/2.2, with a half field of 40.4 degrees.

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
- Half field: 40.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.261 | air | stop |
| 2 | 1.813 | 0.5 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.437 | 0.223 | air | asphere |
| 4 | 5.534 | 0.5 | 1.66 / 20.4 | element 2, asphere |
| 5 | 2.555 | 0.05 | air | asphere |
| 6 | 3.187 | 0.943 | 1.544 / 55.9 | element 3, asphere |
| 7 | -7.423 | 0.231 | air | asphere |
| 8 | -4.907 | 0.35 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.687 | 0.069 | air | asphere |
| 10 | -4.044 | 0.4 | 1.66 / 20.4 | element 5, asphere |
| 11 | -5.211 | 0.684 | air | asphere |
| 12 | -2.143 | 0.5 | 1.515 / 56.5 | element 6, asphere |
| 13 | 3.752 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.191 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.93991 | 1.2044E-02 | 3.1652E-02 | -2.5808E-02 | 1.7281E-02 |
| 3 | 1 | -5.654E-02 | 7.951E-02 | -1.0596E-01 | 6.151E-02 |
| 4 | -1 | -1.187E-01 | 8.3021E-02 | -1.0404E-01 | 4.9159E-02 |
| 5 | -13.358 | -4.8862E-02 | 8.0258E-02 | -6.2083E-02 | 2.1604E-02 |
| 6 | -22.47 | -1.8348E-02 | 6.1627E-02 | -4.688E-02 | 1.301E-02 |
| 7 | -47.831 | -5.5981E-02 | -1.5302E-02 | -6.8982E-03 | 4.1983E-03 |
| 8 | 10.795 | -2.1733E-02 | 2.8317E-02 | -4.4345E-02 | 1.4169E-02 |
| 9 | -8.0843 | -3.6955E-02 | 1.2012E-02 | 7.8435E-04 | -8.041E-04 |
| 10 | -50 | 3.7999E-02 | -1.0694E-01 | 4.8624E-02 | -8.8174E-03 |
| 11 | -1 | 5.2562E-02 | -6.8645E-02 | 2.2258E-02 | -2.4626E-03 |
| 12 | -1.3674 | 7.7208E-03 | -4.0921E-02 | 1.2229E-02 | -1.1067E-03 |
| 13 | -1.0002 | -4.6542E-02 | 7.1018E-03 | -6.5051E-04 | 1.8677E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.11 | mm | 0.0164 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.36 | mm | 0.0509 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.71 | mm | 0.0617 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.23 | mm | 0.0338 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.55 | mm | 0.0364 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -31.68 | mm | 0.253 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.58 | mm | 0.0206 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
