# Miniature camera lens, 6 elements, 4.98 mm, f/2.35

- lens: US9588318B2/embodiment-1
- source: US9588318B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.98
- f_number: 2.35
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
system, image capturing device and portable device". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.98 mm at f/2.35, with a half field of 37.9 degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.375 | air | stop |
| 2 | 1.696 | 0.631 | 1.544 / 55.9 | element 1, asphere |
| 3 | 14.05 | 0.037 | air | asphere |
| 4 | 5.844 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.356 | 0.294 | air | asphere |
| 6 | 8.136 | 0.573 | 1.583 / 30.2 | element 3, asphere |
| 7 | 101.291 | 0.524 | air | asphere |
| 8 | 98.799 | 0.429 | 1.64 / 23.3 | element 4, asphere |
| 9 | 10.168 | 0.176 | air | asphere |
| 10 | 4.702 | 0.397 | 1.583 / 30.2 | element 5, asphere |
| 11 | 5.222 | 0.375 | air | asphere |
| 12 | 3.618 | 0.921 | 1.53 / 55.8 | element 6, asphere |
| 13 | 2.102 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.386 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.51033 | -1.0237E-02 | 8.0727E-03 | -6.3498E-02 | 1.5468E-01 | -2.1392E-01 | 1.5039E-01 | -4.3678E-02 |
| 3 | -26.997 | -1.3578E-01 | 4.2359E-01 | -6.9773E-01 | 7.0096E-01 | -3.899E-01 | 8.0313E-02 | 1.7898E-03 |
| 4 | -15.685 | -2.0471E-01 | 5.5254E-01 | -8.716E-01 | 8.9773E-01 | -5.3162E-01 | 1.2824E-01 | 6.8476E-14 |
| 5 | -17.971 | 5.8794E-02 | 3.0816E-02 | -6.2316E-02 | 1.1384E-01 | -9.0637E-02 | 3.3351E-02 | 1.219E-13 |
| 6 | -11.624 | -4.3219E-02 | 6.1849E-02 | -1.8346E-01 | 3.3296E-01 | -3.4034E-01 | 1.8694E-01 | -3.9034E-02 |
| 7 | 5 | -2.4944E-02 | -1.8604E-02 | 7.6533E-02 | -1.7328E-01 | 1.9936E-01 | -1.1432E-01 | 2.7103E-02 |
| 8 | 1 | -5.8233E-02 | 1.3092E-02 | 9.4298E-03 | -4.5268E-02 | 3.2791E-02 | -8.8998E-03 | 1.1581E-05 |
| 9 | -10 | -1.1341E-02 | -4.6913E-02 | 3.5622E-02 | -1.4439E-02 | 3.2161E-03 | -2.8437E-04 | -3.8462E-06 |
| 10 | -26.156 | 1.2883E-01 | -1.7239E-01 | 9.136E-02 | -2.9484E-02 | 5.0986E-03 | -3.02E-04 | -1.0271E-05 |
| 11 | -90 | 1.1124E-01 | -1.2838E-01 | 6.1432E-02 | -1.8052E-02 | 3.2301E-03 | -3.1703E-04 | 1.2958E-05 |
| 12 | -1.5765 | -1.3569E-01 | 2.1072E-02 | 4.0162E-03 | -1.7726E-03 | 2.4817E-04 | -1.6081E-05 | 4.052E-07 |
| 13 | -3.0943 | -9.5382E-02 | 2.5646E-02 | -4.8418E-03 | 6.0677E-04 | -5.0451E-05 | 2.703E-06 | -7.0491E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.98 | mm | 0.0199 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.48 | mm | 0.0278 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.35 | mm | 0.0508 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.13 | mm | 0.121 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -17.75 | mm | 0.142 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 63.16 | mm | 0.505 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -11.99 | mm | 0.0959 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
