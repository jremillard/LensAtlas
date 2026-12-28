# Miniature camera lens, 5 elements, 6.54 mm, f/2.6

- lens: US10101563B1/embodiment-2
- source: US10101563B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.54
- f_number: 2.6
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEXMAX TECHNOLOGY CO., LTD. from the patent "Five-piece optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 6.54 mm at f/2.6, with a
half field of 24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.611 | air |  |
| 2 | infinity | -0.611 | air | stop |
| 3 | 1.567 | 1.001 | 1.544 / 56 | element 1, asphere |
| 4 | -229.413 | 0.055 | air | asphere |
| 5 | 7.291 | 0.273 | 1.65 / 21.4 | element 2, asphere |
| 6 | 2.106 | 0.412 | air | asphere |
| 7 | 17.396 | 0.273 | 1.544 / 56 | element 3, asphere |
| 8 | 7.03 | 1.52 | air | asphere |
| 9 | -7.614 | 0.327 | 1.544 / 56 | element 4, asphere |
| 10 | 5.003 | 0.049 | air | asphere |
| 11 | 10.837 | 0.64 | 1.65 / 21.4 | element 5, asphere |
| 12 | -18.25 | 0.988 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.24773 | 7.76E-03 | -1.392E-03 | 8.433E-03 | -6.518E-03 | 2.181E-03 |
| 4 | -121.81 | 1.8827E-02 | 3.5652E-02 | -6.5454E-02 | 5.2708E-02 | -1.5311E-02 |
| 5 | 31.644 | -3.0864E-02 | 1.072E-01 | -1.3589E-01 | 1.1564E-01 | -4.2084E-02 |
| 6 | 0.47509 | -1.9836E-02 | 1.506E-01 | -9.2884E-02 | 1.4844E-01 | -6.651E-03 |
| 7 | 58.732 | 3.1381E-02 | 7.992E-02 | -1.2464E-02 | 5.2166E-02 | -2.0777E-02 |
| 8 | -192.67 | 1.3525E-01 | -4.8212E-02 | 1.4924E-01 | -1.3116E-01 | 6.298E-02 |
| 9 | 5.5088 | -1.0722E-01 | 7.521E-03 | -4.647E-03 | 3.787E-03 | -3.09E-04 |
| 10 | -16.54 | -8.5724E-02 | 2.188E-03 | 4.217E-03 | -1.326E-03 | 1E-04 |
| 11 | 13.44 | -4.693E-02 | 2.7003E-02 | -7.33E-03 | 9.08E-04 | -4.7E-05 |
| 12 | -200 | -5.3278E-02 | 3.0552E-02 | -7.285E-03 | 7.78E-04 | -3.3E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.54 | mm | 0.0262 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.85 | mm | 0.0228 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -21.79 | mm | 0.174 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.48 | mm | 0.0438 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.43 | mm | 0.0834 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element2` (calculated -4.6525), `f_element5` (calculated 10.5521): all
  low-Abbe elements print about 1% shorter focal lengths than the d-line index gives, while V=56
  elements match; consistent with computation near 546-555 nm (no wavelength stated).
