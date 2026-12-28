# Wide-angle lens, 7 elements, 1.63 mm, f/2.1

- lens: US10656380B2/embodiment-7
- source: US10656380B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.63
- f_number: 2.1
- half_field_deg: 57.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 1.63 mm at f/2.1, with a half field of 57.5 degrees.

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
- Half field: 57.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -69.662 | 0.364 | 1.669 / 19.5 | element 1, asphere |
| 2 | -17.351 | 0.376 | air | asphere |
| 3 | infinity | 0.015 | air | stop |
| 4 | 12.42 | 0.393 | 1.544 / 56 | element 2, asphere |
| 5 | -1.823 | 0.035 | air | asphere |
| 6 | -3.912 | 0.2 | 1.614 / 26 | element 3, asphere |
| 7 | -12.659 | 0.076 | air | asphere |
| 8 | -7.051 | 0.311 | 1.544 / 56 | element 4, asphere |
| 9 | 2.168 | 0.069 | air | asphere |
| 10 | 1.872 | 0.67 | 1.544 / 56 | element 5, asphere |
| 11 | -0.66 | 0.035 | air | asphere |
| 12 | -1.716 | 0.2 | 1.669 / 19.5 | element 6, asphere |
| 13 | -7.193 | 0.054 | air | asphere |
| 14 | 0.585 | 0.266 | 1.544 / 56 | element 7, asphere |
| 15 | 0.377 | 0.5 | air | asphere |
| 16 | infinity | 0.11 | 1.517 / 64.2 |  |
| 17 | infinity | 0.151 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -77.835 | 1.1541E-01 | -2.8682E-02 | 6.9104E-03 | 2.4623E-03 | 0 | 0 | 0 |
| 2 | -90 | 2.0691E-01 | -1.2096E-01 | 7.565E-02 | -3.4412E-03 | 0 | 0 | 0 |
| 4 | -45.499 | -1.9649E-01 | 2.0821E+00 | -3.2339E+01 | 1.9215E+02 | -4.9703E+02 | 0 | 0 |
| 5 | -7.0638 | -9.2569E-01 | 4.1639E+00 | -4.2375E+01 | 1.4555E+02 | -2.1537E+02 | 0 | 0 |
| 6 | -38.47 | -6.5684E-01 | 3.3676E+00 | -3.905E+01 | 1.201E+02 | -1.6726E+02 | 0 | 0 |
| 7 | -90 | -1.9086E-01 | 1.0295E+00 | -7.0457E+00 | 1.4395E+01 | -1.0493E+01 | 0 | 0 |
| 8 | -8.7525 | -5.7811E-01 | 2.7543E-01 | 2.1262E+00 | -3.4974E+00 | 1.6517E+00 | 1.9817E-01 | 0 |
| 9 | -29.896 | -1.1295E+00 | 4.1793E+00 | -1.5372E+01 | 2.9527E+01 | -2.5077E+01 | 2.7908E+00 | 5.152E+00 |
| 10 | -50.703 | -3.4814E-01 | 7.8292E-01 | -3.9861E+00 | 8.8468E+00 | -8.4173E+00 | 2.7545E+00 | 0 |
| 11 | -1.9948 | -4.2946E-01 | 2.2319E+00 | -8.24E+00 | 1.6894E+01 | -1.8754E+01 | 1.0741E+01 | -2.4888E+00 |
| 12 | -2.0946 | 7.937E-01 | -1.4987E+00 | 2.0576E+00 | -1.902E+00 | 9.0271E-01 | -1.752E-01 | 5.9888E-03 |
| 13 | -66.514 | 6.4087E-01 | -8.1679E-01 | 5.1311E-01 | -2.0726E-01 | 5.5738E-02 | -9.0282E-03 | 6.5831E-04 |
| 14 | -5.0582 | -1.6754E-01 | -1.6091E-01 | 2.2026E-01 | -1.0102E-01 | 2.3672E-02 | -2.8599E-03 | 1.4066E-04 |
| 15 | -2.6518 | -3.0416E-01 | 1.9775E-01 | -9.247E-02 | 2.0536E-02 | -3.7109E-04 | -4.8428E-04 | 4.748E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.63 | mm | 0.00652 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 34.45 | mm | 0.276 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.95 | mm | 0.0236 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.3 | mm | 0.0744 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.01 | mm | 0.0241 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 0.99 | mm | 0.00792 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.42 | mm | 0.0274 | printed | TABLE-US-00018 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.56 | mm | 0.0285 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
