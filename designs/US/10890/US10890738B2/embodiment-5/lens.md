# Miniature camera lens, 5 elements, 5.46 mm, f/2.25

- lens: US10890738B2/embodiment-5
- source: US10890738B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.46
- f_number: 2.25
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.46 mm at f/2.25, with a half field of 22.5 degrees.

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
- Half field: 22.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6 | air | stop |
| 2 | 1.481 | 0.921 | 1.545 / 56.1 | element 1, asphere |
| 3 | -103.396 | 0.054 | air | asphere |
| 4 | 2.891 | 0.22 | 1.66 / 20.4 | element 2, asphere |
| 5 | 1.75 | 0.369 | air | asphere |
| 6 | -3.19 | 0.24 | 1.639 / 23.3 | element 3, asphere |
| 7 | -11.122 | 0.612 | air | asphere |
| 8 | infinity | 0.528 | air |  |
| 9 | -5.71 | 0.513 | 1.66 / 20.4 | element 4, asphere |
| 10 | -2.74 | 0.281 | air | asphere |
| 11 | -1.551 | 0.352 | 1.544 / 56 | element 5, asphere |
| 12 | -3.49 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.10556 | -1.9332E-03 | 1.5922E-02 | -2.2626E-02 | 1.6275E-02 | -5.0129E-03 | 0 | 0 |
| 3 | 51.926 | 2.9898E-02 | -1.3091E-02 | -7.0256E-03 | 8.7338E-03 | -2.4273E-03 | 0 | 0 |
| 4 | -2.173 | -6.9471E-02 | 8.4899E-02 | -3.2696E-02 | 8.2748E-03 | 2.626E-03 | 0 | 0 |
| 5 | -0.27231 | -1.1121E-01 | 1.2894E-01 | 7.4032E-02 | 2.3329E-03 | 2.3885E-02 | 0 | 0 |
| 6 | -9.3478 | 1.2966E-01 | 7.406E-03 | 2.7245E-01 | -6.7397E-01 | 7.8435E-01 | -4.1753E-01 | 0 |
| 7 | -88.004 | 2.0108E-01 | 2.2805E-01 | -6.704E-01 | 1.455E+00 | -1.6347E+00 | 6.6433E-01 | 0 |
| 9 | -17.387 | -4.5338E-02 | 3.7217E-02 | -1.581E-01 | 1.8677E-01 | -1.013E-01 | 2.0585E-02 | 0 |
| 10 | -0.94774 | 1.3023E-02 | -4.3616E-02 | -4.0137E-02 | 6.2773E-02 | -2.6865E-02 | 3.2299E-03 | 2.4578E-04 |
| 11 | -0.96796 | 8.3152E-02 | -1.7653E-01 | 1.4682E-01 | -5.7471E-02 | 1.1375E-02 | -9.0386E-04 | 0 |
| 12 | -0.49222 | 1.2692E-02 | -9.1689E-02 | 1.0447E-01 | -6.2409E-02 | 2.0641E-02 | -3.6573E-03 | 2.7329E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.46 | mm | 0.0218 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.69 | mm | 0.0215 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.27 | mm | 0.0582 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.09 | mm | 0.0567 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.47 | mm | 0.0598 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.48 | mm | 0.0438 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
