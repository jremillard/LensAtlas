# Miniature camera lens, 5 elements, 8.81 mm, f/2.82

- lens: US10175458B2/embodiment-6
- source: US10175458B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.81
- f_number: 2.82
- half_field_deg: 15.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 8.81 mm at f/2.82, with a half field of 15.8 degrees.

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
- Half field: 15.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4.6 | 1.517 / 64.2 |  |
| 2 | infinity | 1.017 | air |  |
| 3 | infinity | -0.517 | air | stop |
| 4 | 2.298 | 1.02 | 1.545 / 56.1 | element 1, asphere |
| 5 | 8.055 | 0.45 | air | asphere |
| 6 | -4.096 | 0.4 | 1.639 / 23.3 | element 2, asphere |
| 7 | -22.191 | 0.067 | air | asphere |
| 8 | 1.646 | 0.473 | 1.544 / 56 | element 3, asphere |
| 9 | 1.822 | 0.316 | air | asphere |
| 10 | -3.742 | 0.518 | 1.66 / 20.4 | element 4, asphere |
| 11 | -2.36 | 0.406 | air | asphere |
| 12 | -2.603 | 0.4 | 1.639 / 23.3 | element 5, asphere |
| 13 | -7.3 | 0.2 | air | asphere |
| 14 | infinity | 4.6 | 1.517 / 64.2 |  |
| 15 | infinity | 0.4 | air |  |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.581 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | -5.2966E-03 | -1.5905E-03 | 2.1775E-04 | -6.6689E-04 | 1.2767E-04 | 0 |
| 5 | 0 | -2.1319E-02 | 2.1096E-03 | -7.9169E-03 | 4.71E-03 | -7.493E-04 | 0 |
| 6 | 0 | 1.7553E-01 | -1.236E-01 | 5.0154E-02 | -7.3018E-03 | -5.1729E-05 | 0 |
| 7 | 0 | 1.9749E-01 | -7.7241E-02 | -1.3346E-02 | 4.0681E-02 | -1.2358E-02 | 0 |
| 8 | 0 | -1.1079E-01 | 3.366E-02 | -6.7299E-02 | 4.6094E-02 | -1.0239E-02 | 2.7123E-04 |
| 9 | 0 | -1.3521E-01 | 8.3895E-02 | -9.0967E-02 | 4.7582E-02 | -1.2512E-02 | 2.2406E-03 |
| 10 | 0 | 1.0374E-01 | -2.3483E-02 | 3.6751E-02 | -4.3945E-02 | 2.5348E-02 | -4.9892E-03 |
| 11 | 0 | 9.0939E-02 | -3.6896E-02 | 3.6651E-02 | -3.1727E-02 | 1.9533E-02 | -4.0623E-03 |
| 12 | 0 | -1.5524E-02 | -4.6331E-02 | 3.5008E-02 | -2.0768E-02 | 1.0514E-02 | -1.6624E-03 |
| 13 | 0 | -3.2493E-02 | -4.6276E-03 | 8.2684E-03 | -3.0145E-03 | 8.0577E-04 | -1.0171E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.81 | mm | 0.0352 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.55 | mm | 0.0444 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.93 | mm | 0.0634 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.11 | mm | 0.129 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.42 | mm | 0.0674 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.55 | mm | 0.0524 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
