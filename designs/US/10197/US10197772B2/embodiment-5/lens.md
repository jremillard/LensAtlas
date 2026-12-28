# Camera lens, 5 elements, 4.05 mm, f/1.52

- lens: US10197772B2/embodiment-5
- source: US10197772B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.05
- f_number: 1.52
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Optical photographing lens system,
image capturing unit and electronic device". It has 5 elements and 6 aspheric surfaces. The focal
length is 4.05 mm at f/1.52, with a half field of 37.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.338 | 1.9 | 1.805 / 25.5 | element 1 |
| 2 | 3.066 | 3.057 | air |  |
| 3 | -3.795 | 1.287 | 1.639 / 23.5 | element 2, asphere |
| 4 | -3.846 | 0.08 | air | asphere |
| 5 | -19.608 | 3.9 | 1.697 / 48.5 | element 3 |
| 6 | -5.156 | 0.651 | air |  |
| 7 | infinity | 2.7 | air | stop |
| 8 | 8.38 | 3.144 | 1.534 / 55.9 | element 4, asphere |
| 9 | -1.002 | 0.076 | air | asphere |
| 10 | -1.022 | 1.311 | 1.639 / 23.5 | element 5, asphere |
| 11 | -5.5 | 2 | air | asphere |
| 12 | infinity | 0.55 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.727 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.26049 | 8.203E-04 | 7.1801E-04 | 0 | 0 |
| 4 | -3.3353 | -4.0015E-03 | 5.8067E-04 | 0 | 0 |
| 8 | 4.3142 | 2.2487E-04 | 2.3093E-04 | -9.0602E-05 | 4.6184E-06 |
| 9 | -6.1537 | -2.1233E-03 | -1.2998E-03 | 2.3414E-04 | -9.0121E-06 |
| 10 | -6.1623 | -4.509E-03 | -6.932E-04 | 2.798E-04 | -1.3967E-05 |
| 11 | -42.934 | -3.0627E-03 | 8.8081E-04 | 7.7878E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.05 | mm | 0.0162 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.16 | mm | 0.0653 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 50.74 | mm | 0.406 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.03 | mm | 0.0722 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.9 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.22 | mm | 0.0178 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
