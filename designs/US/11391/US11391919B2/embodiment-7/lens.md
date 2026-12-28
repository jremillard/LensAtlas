# Telephoto lens, 6 elements, 17.07 mm, f/3.3

- lens: US11391919B2/embodiment-7
- source: US11391919B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.07
- f_number: 3.3
- half_field_deg: 8.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 17.07 mm at f/3.3, with a half field of 8.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.148 | air |  |
| 2 | 3.568 | 2.455 | 1.534 / 55.9 | element 1, asphere |
| 3 | -21.803 | 0.035 | air | asphere |
| 4 | -19.944 | 0.286 | 1.584 / 28.2 | element 2, asphere |
| 5 | 62.952 | 0.375 | air | asphere |
| 6 | -37.359 | 0.468 | 1.587 / 26.6 | element 3, asphere |
| 7 | 3.212 | 0.326 | air | asphere |
| 8 | infinity | 0.035 | air | stop |
| 9 | 4.414 | 0.916 | 1.534 / 55.9 | element 4, asphere |
| 10 | 100 | 0.612 | air | asphere |
| 11 | -8.551 | 0.342 | 1.614 / 26 | element 5, asphere |
| 12 | 7.028 | 0.176 | air | asphere |
| 13 | infinity | -0.126 | air |  |
| 14 | 5.435 | 0.549 | 1.72 / 13.5 | element 6, asphere |
| 15 | 28.324 | 1 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 7.327 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.55585 | 1.1585E-03 | 6.5827E-05 | 9.2259E-06 | -1.4932E-06 | 5.01E-07 | -7.1509E-08 | 4.7204E-09 |
| 3 | -72.734 | 7.7434E-04 | -8.0715E-04 | 5.3698E-04 | -2.4816E-05 | -3.9739E-05 | 1.0231E-05 | -7.4965E-07 |
| 4 | 66.435 | 3.719E-02 | -2.1044E-02 | 7.0051E-03 | -1.2804E-03 | 9.8882E-05 | 3.7426E-06 | -7.184E-07 |
| 5 | 12.86 | 4.5654E-02 | -3.1239E-02 | 8.9255E-03 | -1.1605E-03 | -4.0804E-05 | 3.1367E-05 | -2.628E-06 |
| 6 | -99 | -4.1259E-02 | 1.1058E-02 | 3.36E-05 | -9.9411E-04 | 3.0432E-04 | -3.8381E-05 | 1.7618E-06 |
| 7 | -6.0025 | -5.3606E-02 | 3.6191E-02 | -1.3104E-02 | 2.5951E-03 | -2.1911E-04 | 7.8396E-06 | 0 |
| 9 | -13.869 | 1.9912E-02 | 5.1141E-03 | -6.0399E-03 | 1.189E-03 | 1.7776E-05 | 0 | 0 |
| 10 | 90 | 3.0326E-02 | -5.1505E-03 | -7.8238E-03 | 2.6545E-03 | -2.0767E-04 | 0 | 0 |
| 11 | -73.678 | 1.6225E-02 | -5.5938E-02 | 2.1173E-02 | -6.8933E-03 | 2.1903E-03 | -3.3014E-04 | 0 |
| 12 | 9.91 | 1.2918E-02 | -4.7796E-02 | 2.282E-02 | -5.3929E-03 | 7.6016E-04 | -6.3848E-05 | 0 |
| 14 | -20.266 | -9.0917E-03 | 7.505E-03 | -2.4412E-04 | -7.7925E-04 | 2.9432E-04 | -3.5838E-05 | 0 |
| 15 | -99 | -1.6999E-02 | 8.9101E-03 | -1.3977E-03 | 4.8306E-04 | -3.5155E-04 | 1.1776E-04 | -1.36E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.07 | mm | 0.0683 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.94 | mm | 0.0475 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -25.89 | mm | 0.207 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.02 | mm | 0.0402 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.62 | mm | 0.069 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.23 | mm | 0.0498 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.25 | mm | 0.074 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
