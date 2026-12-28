# Miniature camera lens, 4 elements, 1.29 mm, f/2.45

- lens: US8441745B2/embodiment-2
- source: US8441745B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.29
- f_number: 2.45
- half_field_deg: 44.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens assembly for
image taking". It has 4 elements and 8 aspheric surfaces. The focal length is 1.29 mm at f/2.45,
with a half field of 44.9 degrees.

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
- Half field: 44.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.3993 | 1.047 | 1.544 / 55.9 | element 1, asphere |
| 2 | -6.4928 | 0.475 | air | asphere |
| 3 | infinity | 0.074 | air | stop |
| 4 | -0.81327 | 0.386 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.84827 | 0.025 | air | asphere |
| 6 | 1.19942 | 0.902 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.4946 | 0.111 | air | asphere |
| 8 | -0.29934 | 0.272 | 1.634 / 23.8 | element 4, asphere |
| 9 | -0.68456 | 0.4 | air | asphere |
| 10 | infinity | 0.4 | 1.516 / 64.1 |  |
| 11 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | 1.48524E-01 | -7.19081E-02 | 2.36915E-02 | -3.56692E-03 | 0 | 0 |
| 2 | -21.2154 | 4.04E-01 | -6.06725E-01 | 4.98249E-01 | -2.15125E-01 | 0 | 0 |
| 4 | 1.62956 | 2.75495E-01 | -6.93434E+00 | 1.13701E+02 | -6.49132E+02 | -4.69659E-08 | -3.45169E-08 |
| 5 | 1.23795 | -7.692E-01 | 4.00938E+00 | -5.50363E-01 | -1.07179E+01 | -5.76446E-08 | -3.5573E-08 |
| 6 | -24.9291 | 3.42038E-01 | -4.62094E-01 | 6.33057E-01 | -2.87204E-01 | 0 | 0 |
| 7 | -3.24218 | -8.78871E-01 | 1.61465E+00 | -1.59886E+00 | 1.6737E+00 | 0 | 0 |
| 8 | -2.17596 | 3.94783E-01 | -1.03749E+00 | 1.60349E+00 | -4.79334E-01 | 0 | 0 |
| 9 | -4.28093 | 1.04708E+00 | -1.37697E+00 | 9.88754E-01 | -2.98073E-01 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.29 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.89 | mm | 0.119 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.55 | mm | 0.1 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.79 | mm | 0.00632 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.16 | mm | 0.00928 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
