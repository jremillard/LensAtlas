# Miniature camera lens, 4 elements, 3.85 mm, f/2.8

- lens: US7274518B1/embodiment-1
- source: US7274518B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.85
- f_number: 2.8
- half_field_deg: 29.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical system for taking
image". It has 4 elements and 8 aspheric surfaces. The focal length is 3.85 mm at f/2.8, with a half
field of 29.9 degrees.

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
- Half field: 29.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.02 | air | stop |
| 2 | 1.75798 | 0.609 | 1.543 / 60.3 | element 1, asphere |
| 3 | 99.87 | 0.247 | air | asphere |
| 4 | -100 | 0.429 | 1.606 / 26.6 | element 2, asphere |
| 5 | 3.071 | 0.534 | air | asphere |
| 6 | -2.51471 | 0.529 | 1.53 / 55.8 | element 3, asphere |
| 7 | -1.74459 | 0.07 | air | asphere |
| 8 | 1.14253 | 0.521 | 1.53 / 55.8 | element 4, asphere |
| 9 | 0.98254 | 0.45 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.1 |  |
| 11 | infinity | 0.4 | air |  |
| 12 | infinity | 0.55 | 1.517 / 64.1 |  |
| 13 | infinity | 0.304 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.188592 | 8.13905E-03 | -4.06376E-02 | 5.04608E-02 | -2.48135E-04 | 0 |
| 3 | 0 | -2.35664E-02 | 1.75148E-02 | -4.68464E-02 | 1.44328E-01 | 0 |
| 4 | -1 | -3.11759E-02 | -2.29712E-01 | 4.19668E-01 | -1.425E-01 | 0 |
| 5 | 3.7254 | 5.91267E-02 | -2.55755E-01 | 2.74685E-01 | -1.05927E-01 | 2.25516E-02 |
| 6 | -19.3123 | 3.03524E-01 | -2.47497E-01 | 8.81763E-02 | -8.67488E-03 | -8.94778E-03 |
| 7 | -0.661402 | 1.8763E-01 | 5.13582E-03 | -3.97924E-02 | 6.98065E-03 | 0 |
| 8 | -3.27334 | -1.0284E-01 | 2.63414E-02 | -6.22869E-03 | 4.2288E-04 | 0 |
| 9 | -3.41895 | -1.03449E-01 | 3.26416E-02 | -1.16731E-02 | 2.23362E-03 | -2.08398E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.85 | mm | 0.0154 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.27 | mm | 0.0262 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.85 | mm | 0.0388 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.6 | mm | 0.0688 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 100.01 | mm | 0.8 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- **Doubtful value** `f_element2` (calculated -4.90896): patent rounds indices to three decimals; f2
  about 1% off.
- **Doubtful value** `f_element3` (calculated 8.6825): patent rounds indices to three decimals; f3
  about 1% off (1.530 printed, 1.535 likely).
- **Doubtful value** `f_element4` (calculated 103.386): patent rounds indices to three decimals;
  very weak element, f4=100.01 is sensitive (calc 103.4).
