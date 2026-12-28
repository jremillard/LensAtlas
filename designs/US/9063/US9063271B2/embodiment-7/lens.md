# Miniature camera lens, 6 elements, 5.01 mm, f/2.4

- lens: US9063271B2/embodiment-7
- source: US9063271B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.01
- f_number: 2.4
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly
and image capturing device". It has 6 elements and 12 aspheric surfaces. The focal length is 5.01 mm
at f/2.4, with a half field of 36.3 degrees.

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
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.27 | air | stop |
| 2 | 1.908 | 0.68 | 1.543 / 56.5 | element 1, asphere |
| 3 | 38.232 | 0.209 | air | asphere |
| 4 | -3.056 | 0.38 | 1.639 / 23.5 | element 2, asphere |
| 5 | -12.254 | 0.248 | air | asphere |
| 6 | 3.726 | 0.444 | 1.53 / 55.8 | element 3, asphere |
| 7 | -19.186 | 0.275 | air | asphere |
| 8 | -1.878 | 0.38 | 1.632 / 23.4 | element 4, asphere |
| 9 | -2.597 | 0.293 | air | asphere |
| 10 | -6.729 | 0.791 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.776 | 0.35 | air | asphere |
| 12 | -3.681 | 0.449 | 1.53 / 55.8 | element 6, asphere |
| 13 | 2.614 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.708 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.019671 | -6.1624E-03 | -9.3806E-03 | 1.0091E-02 | -2.2053E-02 | 1.2378E-02 | -5.8264E-03 |
| 3 | 18.159 | -2.3127E-02 | -1.9956E-03 | -2.8064E-03 | -3.9005E-02 | 3.5874E-02 | -1.0073E-02 |
| 4 | -23.895 | -5.635E-02 | 1.1552E-01 | -9.8662E-02 | 2.1842E-02 | 2.8379E-02 | -1.1922E-02 |
| 5 | 19.982 | -1.6186E-02 | 6.9865E-02 | -5.4074E-02 | 2.7104E-02 | -4.3518E-03 | 2.567E-03 |
| 6 | -1 | -1.2542E-01 | -1.8111E-02 | 6.3779E-03 | 1.9466E-03 | -2.505E-02 | 1.6085E-02 |
| 7 | -1 | -1.5408E-02 | -7.5667E-02 | 2.9074E-02 | -6.0222E-03 | -7.6631E-03 | 3.4876E-03 |
| 8 | 0.8913 | 1.6058E-01 | -1.436E-01 | 1.2763E-01 | -7.8736E-02 | 2.6795E-02 | -3.0103E-03 |
| 9 | 1.5943 | 8.5843E-02 | -7.0767E-02 | 4.5974E-02 | -1.9302E-02 | 5.1006E-03 | -1.5507E-04 |
| 10 | -1 | -5.8606E-02 | 3.1859E-02 | -1.6661E-02 | 3.4636E-03 | 1.8459E-05 | -3.6905E-05 |
| 11 | -1.5232 | 1.6776E-02 | -1.8888E-03 | 8.4907E-03 | -4.2817E-03 | 7.8711E-04 | -5.3697E-05 |
| 12 | -1.0002 | -2.6783E-02 | 8.3666E-03 | -7.9329E-04 | 2.6178E-05 | 5.609E-06 | -5.9509E-07 |
| 13 | -12.579 | -3.0225E-02 | 5.3147E-03 | -8.2935E-04 | 7.8508E-05 | -5.2473E-06 | 2.5025E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.01 | mm | 0.02 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.67 | mm | 0.0294 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.47 | mm | 0.0518 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.93 | mm | 0.0474 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.49 | mm | 0.108 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.2 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.81 | mm | 0.0225 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
