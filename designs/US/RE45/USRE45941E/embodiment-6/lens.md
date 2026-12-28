# Miniature camera lens, 5 elements, 4.986 mm, f/2.8

- lens: USRE45941E/embodiment-6
- source: USRE45941E
- example: Embodiment 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.986
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens for solid-state
image pickup element". It has 5 elements and 10 aspheric surfaces. The focal length is 4.986 mm at
f/2.8.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.084 | 0.604 | 1.5311 / 56 | element 1, stop, asphere |
| 2 | -21.296 | 0.222 | air | asphere |
| 3 | -3.958 | 0.3 | 1.6142 / 25.58 | element 2, asphere |
| 4 | 13.768 | 0.323 | air | asphere |
| 5 | 3.075 | 0.497 | 1.5311 / 56 | element 3, asphere |
| 6 | 4.139 | 0.624 | air | asphere |
| 7 | -2.412 | 0.87 | 1.5247 / 56.26 | element 4, asphere |
| 8 | -1.484 | 0.208 | air | asphere |
| 9 | 3.407 | 0.955 | 1.5247 / 56.26 | element 5, asphere |
| 10 | 1.561 | 0.802 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.674 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.168 | -6.789E-03 | 2.618E-04 | -1.386E-02 | 3.682E-03 | -9.711E-03 | 4.535E-03 | -2.955E-03 |
| 2 | 0 | 1.842E-02 | -2.358E-02 | -1.51E-02 | -1.166E-02 | 3.03E-03 | 0 | 0 |
| 3 | -1.423 | 1.465E-01 | -1.117E-01 | 5.082E-02 | -1.681E-02 | -1.391E-02 | 1.334E-02 | 0 |
| 4 | 0 | 9.611E-02 | -4.021E-02 | 1.153E-02 | 1.421E-02 | -1.461E-02 | 5.55E-03 | 0 |
| 5 | -11.809 | -4.518E-02 | -5.504E-03 | -2.914E-03 | 2.385E-03 | 0 | 0 | 0 |
| 6 | 0.275 | -4.104E-02 | -3.503E-03 | -5.896E-05 | 6.932E-04 | 0 | 0 | 0 |
| 7 | -0.378 | 5.684E-02 | -4.751E-02 | 2.584E-02 | -7.29E-03 | 9.508E-04 | 0 | 0 |
| 8 | -0.649 | 3.092E-02 | -6.249E-03 | -1.018E-03 | 1.379E-03 | -1.373E-04 | 0 | 0 |
| 9 | -5.62 | -6.971E-02 | 1.55E-02 | -1.986E-03 | 4.363E-05 | 2.079E-05 | -1.571E-06 | -1.765E-08 |
| 10 | -4.276 | -4.447E-02 | 1.07E-02 | -2.036E-03 | 2.489E-04 | -1.996E-05 | 1E-06 | -2.448E-08 |
| 12 | 0.00303 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.986 | mm | 0.0199 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.606 | mm | 0.0288 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.558 | mm | 0.0445 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number.
