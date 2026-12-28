# Wide-angle lens, 6 elements, 3.88 mm, f/2.44

- lens: US9557534B1/embodiment-6
- source: US9557534B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2.44
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.88 mm at f/2.44, with a half field of 65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.769 | 0.617 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.932 | 1.489 | air | asphere |
| 3 | -7.996 | 1.455 | 1.544 / 55.9 | element 2, asphere |
| 4 | -4.198 | 0.202 | air | asphere |
| 5 | infinity | -0.152 | air | stop |
| 6 | 3.317 | 1.627 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.174 | 0.052 | air | asphere |
| 8 | -22.033 | 0.53 | 1.639 / 23.5 | element 4, asphere |
| 9 | 2.517 | 0.386 | air | asphere |
| 10 | -32.599 | 0.863 | 1.544 / 55.9 | element 5, asphere |
| 11 | -3.007 | 1.449 | air | asphere |
| 12 | -3.43 | 0.518 | 1.544 / 55.9 | element 6, asphere |
| 13 | 10.85 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.365 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.72513 | -1.9725E-04 | -2.8208E-03 | 3.4282E-04 | -1.5633E-05 | 2.4007E-07 | 0 | 0 |
| 2 | -0.73563 | 1.5388E-02 | -4.5116E-03 | 4.7475E-04 | 1.5726E-04 | -7.4757E-05 | 0 | 0 |
| 3 | -74.048 | -2.1351E-02 | 4.9717E-03 | -2.7466E-03 | 4.3372E-04 | 1.424E-06 | 0 | 0 |
| 4 | -4.2933 | -1.3148E-02 | -4.0428E-04 | 8.3617E-04 | -6.6283E-05 | 3.8437E-05 | 0 | 0 |
| 6 | 1.1483 | -1.0222E-02 | -1.0645E-03 | -4.2807E-03 | 3.2199E-03 | -1.2692E-03 | 0 | 0 |
| 7 | -0.48697 | 4.4298E-02 | -4.3986E-02 | 2.4696E-02 | -8.874E-03 | 1.3268E-03 | 0 | 0 |
| 8 | -71.058 | -4.3706E-02 | 1.2156E-02 | -1.5556E-02 | 1.232E-02 | -4.8132E-03 | 7.9096E-04 | 0 |
| 9 | -11.766 | 5.2636E-03 | 4.6728E-03 | -5.1849E-03 | 2.9221E-03 | -7.9705E-04 | 9.0021E-05 | 0 |
| 10 | 54.872 | 1.0499E-03 | 8.68E-03 | -1.6016E-03 | -3.7647E-04 | 2.2291E-04 | -3.3617E-05 | 0 |
| 11 | -0.45211 | 9.8766E-03 | 2.5355E-03 | 6.8743E-04 | -1.3659E-04 | 5.0595E-05 | -1.0122E-05 | 0 |
| 12 | -0.05425 | -1.4542E-03 | 1.0034E-03 | 6.8754E-04 | -2.3659E-04 | 3.406E-05 | -2.3078E-06 | 6.0881E-08 |
| 13 | -57.462 | -5.7387E-03 | -1.4821E-03 | 5.8416E-04 | -1.0936E-04 | 1.1129E-05 | -6.1745E-07 | 1.4818E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.26 | mm | 0.0661 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.31 | mm | 0.114 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.7 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.5 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.03 | mm | 0.0482 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.73 | mm | 0.0378 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
