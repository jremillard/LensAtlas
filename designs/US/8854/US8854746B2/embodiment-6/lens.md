# Miniature camera lens, 5 elements, 3.81 mm, f/2.08

- lens: US8854746B2/embodiment-6
- source: US8854746B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.81
- f_number: 2.08
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.81 mm at f/2.08, with a
half field of 39.4 degrees.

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
- Half field: 39.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.265 | air | stop |
| 2 | 1.609 | 0.649 | 1.544 / 55.9 | element 1, asphere |
| 3 | 6.006 | 0.069 | air | asphere |
| 4 | infinity | 0.256 | air |  |
| 5 | -2.681 | 0.241 | 1.634 / 23.8 | element 2, asphere |
| 6 | -100 | 0.112 | air | asphere |
| 7 | 2.859 | 0.596 | 1.544 / 55.9 | element 3, asphere |
| 8 | -4.611 | 0.406 | air | asphere |
| 9 | -0.93 | 0.474 | 1.634 / 23.8 | element 4, asphere |
| 10 | -0.889 | 0.05 | air | asphere |
| 11 | 2.644 | 0.59 | 1.634 / 23.8 | element 5, asphere |
| 12 | 1.178 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.4008 | 1.3505E-01 | -5.0508E-02 | 7.9729E-02 | -1.9439E-01 | 2.6066E-01 | -1.4071E-01 | 0 |
| 3 | -1 | -2.2794E-02 | -5.2846E-02 | 5.0548E-02 | -7.2576E-02 | -1.1791E-01 | 8.6809E-02 | 0 |
| 5 | 0.3955 | -1.1233E-01 | 1.2368E-01 | -1.1073E-01 | 1.6393E-01 | -4.2934E-01 | 2.8949E-01 | 0 |
| 6 | -90 | -2.8196E-01 | 5.2154E-01 | -6.1721E-01 | 6.5195E-01 | -4.9295E-01 | 1.8654E-01 | 0 |
| 7 | -31.417 | -9.35E-02 | -1.588E-03 | 8.3109E-02 | -1.2871E-01 | 2.9824E-02 | 0 | 0 |
| 8 | 4.0009 | 1.1872E-02 | -1.8912E-01 | 1.8351E-01 | -9.9426E-02 | 2.1156E-02 | 0 | 0 |
| 9 | -1.8397 | 1.1838E-01 | -5.7638E-01 | 6.703E-01 | -2.9498E-01 | 5.3565E-02 | -4.8606E-03 | 0 |
| 10 | -3.1506 | -2.0098E-01 | 1.5263E-01 | -1.8971E-01 | 1.9579E-01 | -8.3819E-02 | 1.2224E-02 | 0 |
| 11 | -3.7738 | -2.7829E-01 | 1.7152E-01 | -8.9855E-02 | 2.4902E-02 | -3.7111E-03 | 3.3923E-04 | -1.4769E-05 |
| 12 | -8.1126 | -1.0907E-01 | 5.0957E-02 | -2.2083E-02 | 5.9007E-03 | -9.5221E-04 | 8.2497E-05 | -2.8401E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.0152 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.84 | mm | 0.0307 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.35 | mm | 0.0348 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.34 | mm | 0.0267 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.81 | mm | 0.0465 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.97 | mm | 0.0318 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
