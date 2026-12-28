# Telephoto lens, 6 elements, 14.55 mm, f/3

- lens: US11391919B2/embodiment-1
- source: US11391919B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.55
- f_number: 3
- half_field_deg: 9.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 14.55 mm at f/3, with a half field of 9.7 degrees.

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
- Half field: 9.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.009 | air |  |
| 2 | 3.425 | 2.06 | 1.544 / 56 | element 1, asphere |
| 3 | -27.974 | 0.035 | air | asphere |
| 4 | -24.82 | 0.369 | 1.584 / 28.2 | element 2, asphere |
| 5 | 11.831 | 0.375 | air | asphere |
| 6 | 11.832 | 0.301 | 1.584 / 28.2 | element 3, asphere |
| 7 | 3.79 | 0.288 | air | asphere |
| 8 | infinity | 0.144 | air | stop |
| 9 | 8.245 | 1.722 | 1.544 / 56 | element 4, asphere |
| 10 | -26.574 | 0.74 | air | asphere |
| 11 | -5.755 | 0.535 | 1.583 / 30.2 | element 5, asphere |
| 12 | 6.672 | 0.19 | air | asphere |
| 13 | infinity | -0.046 | air |  |
| 14 | 5.11 | 0.646 | 1.669 / 19.5 | element 6, asphere |
| 15 | 39.317 | 1 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 4.955 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.49221 | 1.0965E-03 | 1.8545E-04 | -3.8904E-05 | 1.6298E-05 | -4.0112E-06 | 5.7654E-07 | -3.1903E-08 |
| 3 | -99 | 3.3819E-03 | -3.4588E-03 | 3.4473E-03 | -1.5467E-03 | 3.8228E-04 | -4.9198E-05 | 2.5656E-06 |
| 4 | 66.075 | 3.661E-02 | -2.7742E-02 | 1.4708E-02 | -4.9258E-03 | 1.0206E-03 | -1.1895E-04 | 6.058E-06 |
| 5 | 20.965 | 5.2336E-02 | -4.196E-02 | 1.7091E-02 | -3.8651E-03 | 1.9692E-04 | 7.5719E-05 | -9.4999E-06 |
| 6 | -81.884 | -2.9979E-02 | -7.505E-03 | 1.0814E-02 | -4.1409E-03 | 6.7411E-04 | -2.3695E-05 | -3.3994E-06 |
| 7 | -6.9431 | -4.9448E-02 | 1.7378E-02 | 1.1742E-03 | -1.9155E-03 | 6.3811E-04 | -7.8807E-05 | 0 |
| 9 | -20.797 | 1.1323E-02 | 9.5474E-04 | -5.2218E-04 | 4.3682E-04 | -5.8929E-05 | 0 | 0 |
| 10 | -99 | 2.6173E-02 | -1.7582E-02 | 2.4802E-03 | 3.604E-04 | -7.7546E-05 | 0 | 0 |
| 11 | -47.943 | 1.0111E-02 | -7.0098E-02 | 3.4168E-02 | -1.4441E-02 | 5.026E-03 | -8.026E-04 | 0 |
| 12 | 11.116 | 3.2327E-02 | -8.3259E-02 | 4.8703E-02 | -1.655E-02 | 3.4166E-03 | -3.5586E-04 | 0 |
| 14 | -20.198 | 2.7429E-03 | -9.2561E-03 | 8.9746E-03 | -3.7164E-03 | 8.0752E-04 | -8.8524E-05 | 0 |
| 15 | -88.749 | -2.1552E-02 | 1.0302E-02 | -2.2667E-03 | 9.4965E-04 | -5.6502E-04 | 1.6442E-04 | -1.9328E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.55 | mm | 0.0582 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.74 | mm | 0.0459 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.66 | mm | 0.109 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.68 | mm | 0.0774 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.77 | mm | 0.0942 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.22 | mm | 0.0418 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.71 | mm | 0.0697 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
