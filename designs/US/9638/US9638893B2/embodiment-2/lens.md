# Miniature camera lens, 3 elements, 2.411 mm, f/2.22

- lens: US9638893B2/embodiment-2
- source: US9638893B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.411
- f_number: 2.22
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 2.411 mm at
f/2.22, with a half field of 36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.840352226 | 0.468 | 1.535 / 56.07 | element 1, asphere |
| 2 | 2.271975602 | 0.148 | air | asphere |
| 3 | infinity | 0.277 | air | stop |
| 4 | -1.157324239 | 0.349 | 1.642 / 22.46 | element 2, asphere |
| 5 | -1.968404008 | 0.221 | air | asphere |
| 6 | 1.151874235 | 0.559 | 1.544 / 56.09 | element 3, asphere |
| 7 | 1.338105159 | 0.123 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.13 |  |
| 9 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2019203 | 3.944883E-02 | 4.774062E-01 | -1.52878E+00 | 5.133947E+00 | -6.250496E+00 | 1.068803E+00 | 7.995491E+00 |
| 2 | 15.28275 | -1.67049E-01 | 3.857435E+00 | -7.091408E+01 | 6.365801E+02 | -3.141002E+03 | 7.962834E+03 | -8.268637E+03 |
| 4 | 3.743939 | -4.266331E-01 | -1.423859E+00 | 4.119587E+01 | -3.456462E+02 | 1.495452E+03 | -2.747802E+03 | 1.443133E+03 |
| 5 | -12.07814 | -1.696843E+00 | 5.164775E+00 | -1.445541E+01 | 2.876958E+01 | -2.6624E+01 | 1.661634E+01 | -1.327827E+01 |
| 6 | -12.7686 | -7.396546E-01 | 4.449101E-01 | 2.622372E-01 | -2.510946E-01 | -1.04803E-01 | 1.462137E-01 | -3.676651E-02 |
| 7 | -3.034004 | -5.308488E-01 | 4.374142E-01 | -3.111192E-01 | 1.354257E-01 | -2.652902E-02 | -1.203306E-03 | 7.805611E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.411 | mm | 0.00964 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.232 | mm | 0.0179 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.221 | mm | 0.0418 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.36 | mm | 0.0589 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
