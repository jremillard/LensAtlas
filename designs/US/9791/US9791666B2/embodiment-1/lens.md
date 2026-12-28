# Miniature camera lens, 4 elements, 3.45 mm, f/2.32

- lens: US9791666B2/embodiment-1
- source: US9791666B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.45
- f_number: 2.32
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 3.45 mm at f/2.32, with a half field of 20 degrees.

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
- Half field: 20.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.19 | air | stop |
| 2 | 1.123 | 0.56 | 1.544 / 55.9 | element 1, asphere |
| 3 | -9.22 | 0.05 | air | asphere |
| 4 | 4.086 | 0.23 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.325 | 0.774 | air | asphere |
| 6 | -11.884 | 0.685 | 1.639 / 23.5 | element 3, asphere |
| 7 | -2.504 | 0.348 | air | asphere |
| 8 | -0.959 | 0.28 | 1.639 / 23.5 | element 4, asphere |
| 9 | -2.192 | 0.3 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.124 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.173 | 1.7222E-01 | 2.2662E-02 | -1.7098E-01 | 3.3351E-01 | -2.4064E-01 | -5.8272E-02 |
| 3 | -10.621 | 1.1024E-02 | 1.7815E-01 | -6.4369E-01 | 1.1001E+00 | -1.0941E+00 | 4.2789E-01 |
| 4 | -50 | -5.7152E-02 | 2.8392E-01 | -4.5891E-01 | 3.9E-01 | 2.0339E-01 | -3.1568E-01 |
| 5 | -0.93024 | -8.6641E-02 | 1.5015E-01 | 1.7902E+00 | -8.5615E+00 | 1.8464E+01 | -1.3938E+01 |
| 6 | -50 | -1.4742E-01 | -1.2787E-01 | -9.6081E-02 | 9.3203E-02 | -9.1539E-01 | -6.1263E-02 |
| 7 | -3.9458 | -1.3117E-01 | 6.9403E-01 | -2.7347E+00 | 5.5401E+00 | -5.4094E+00 | 1.9981E+00 |
| 8 | -0.19861 | -1.3293E-01 | 2.2819E+00 | -7.7355E+00 | 1.3794E+01 | -1.1804E+01 | 3.9025E+00 |
| 9 | 1.3957 | -1.243E-01 | 6.5623E-01 | -1.6393E+00 | 2.016E+00 | -1.1888E+00 | 2.6765E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.45 | mm | 0.0138 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.88 | mm | 0.015 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.17 | mm | 0.0254 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.83 | mm | 0.0386 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.93 | mm | 0.0234 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
