# Infrared lens, 6 elements, 1.63 mm, f/1.27

- lens: US10509202B2/embodiment-3
- source: US10509202B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: infrared lens
- elements: 6
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.63
- f_number: 1.27
- half_field_deg: 60.1
- wavelength_um: 0.865
- reading: program

## Description

An infrared lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces. The focal length
is 1.63 mm at f/1.27, with a half field of 60.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.865 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.781 | 0.75 | 1.79 / 46.5 | element 1 |
| 2 | 3.077 | 0.753 | air |  |
| 3 | 6.403 | 0.365 | 1.536 / 55.9 | element 2, asphere |
| 4 | 1.613 | 0.804 | air | asphere |
| 5 | 2.629 | 0.424 | 1.637 / 20.4 | element 3, asphere |
| 6 | 9.917 | 0.9 | air | asphere |
| 7 | -1.53 | 0.58 | 1.637 / 20.4 | element 4, asphere |
| 8 | -2.243 | 0.004 | air | asphere |
| 9 | infinity | 0.046 | air | stop |
| 10 | 2.775 | 1.598 | 1.619 / 23.3 | element 5, asphere |
| 11 | -3.018 | 1.517 | air | asphere |
| 12 | 4.827 | 1.592 | 1.619 / 23.3 | element 6, asphere |
| 13 | 8.62 | 0.3 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.308 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -90 | -7.7547E-03 | 1.0848E-02 | -2.4779E-03 | 2.5913E-04 | 8.0366E-06 | -2.3076E-06 | 0 |
| 4 | -1.3836 | -7.2248E-02 | 4.7393E-02 | -2.1791E-02 | 7.564E-03 | -1.4667E-03 | 1.0757E-04 | 0 |
| 5 | -5.3579 | 1.0883E-03 | -1.6036E-02 | -2.1441E-02 | 1.8449E-02 | -4.6558E-03 | 3.9025E-04 | 0 |
| 6 | -90 | 2.4047E-02 | -3.0331E-02 | 3.0567E-03 | 4.9548E-03 | -9.0221E-04 | 0 | 0 |
| 7 | -0.22123 | 1.2449E-01 | -9.6481E-02 | 7.4049E-02 | -3.593E-02 | 1.0905E-02 | -1.2876E-03 | 0 |
| 8 | -2.8163 | -8.3454E-03 | -1.6167E-02 | 1.5427E-02 | -5.6225E-03 | 7.3441E-04 | 1.8583E-04 | 0 |
| 10 | -3.6001 | -4.2019E-02 | 2.3349E-02 | -1.0547E-02 | 3.1489E-03 | -4.8879E-04 | 3.9151E-05 | 0 |
| 11 | -0.90306 | -1.5899E-02 | 6.6461E-03 | -5.9921E-03 | 3.2241E-03 | -9.0053E-04 | 1.0713E-04 | 0 |
| 12 | -1.1393 | -3.02E-02 | -1.8788E-03 | -3.3176E-03 | 2.878E-03 | -1.5009E-03 | 3.9619E-04 | -3.8631E-05 |
| 13 | 5.8206 | -1.2138E-02 | -1.302E-02 | -5.3708E-04 | 1.4522E-03 | -2.7073E-04 | 9.4502E-06 | 8.8666E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.63 | mm | 0.00652 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.98 | mm | 0.0478 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.13 | mm | 0.033 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.07 | mm | 0.0886 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.61 | mm | 0.0209 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 15.28 | mm | 0.122 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
