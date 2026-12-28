# Zoom lens, 9 elements, 13.4 to 22.78 mm, f/5.12 to 5.93

- lens: US12809137B2/example-3
- source: US12809137B2
- example: Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.4 to 22.78
- f_number: 5.12 to 5.93
- half_field_deg: 51.4 to 31.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 9 elements and 7 aspheric surfaces. The focal length is 13.4 to 22.78 mm
at f/5.12 to 5.93, with a half field of 51.4 to 31.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 13.4 | 5.12 | 51.4 | 22.21 | 1.46 | 22.56 |
| 2 | 18.95 | 5.59 | 36.9 | 9.53 | 3.01 | 24.68 |
| 3 | 22.78 | 5.93 | 31.1 | 4.35 | 4.01 | 26.09 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.7557 | 0.9998 | 1.48749 / 70.24 | element 1 |
| 2 | 14.918 | 5.1212 | air |  |
| 3 | 67.5307 | 1.5924 | 1.54436 / 56.03 | element 2, asphere |
| 4 | 10.6538 | 6.3817 | air | asphere |
| 5 | -65.7745 | 3.5923 | 1.66121 / 20.35 | element 3, asphere |
| 6 | -44.6192 | d6 | air | asphere |
| 7 | -72.8305 | 1.4005 | 1.54436 / 56.03 | element 4, asphere |
| 8 | -13.7318 | 0.0498 | air | asphere |
| 9 | infinity | 5.0068 | air | stop |
| 10 | 7.7442 | 1.7598 | 1.43875 / 94.66 | element 5 |
| 11 | 312.6557 | 0.45 | 1.76385 / 48.49 | element 6 |
| 12 | 10.512 | 4.821 | air |  |
| 13 | 17.5355 | 4.7602 | 1.52841 / 76.45 | element 7 |
| 14 | -8.7599 | 0.7502 | 1.72916 / 54.68 | element 8 |
| 15 | -13.3586 | d15 | air | asphere |
| 16 | 81.3638 | 0.7498 | 1.816 / 46.62 | element 9 |
| 17 | 14.5664 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 4.3733536E-05 | -9.9772455E-07 | 4.9400215E-09 | 0 |
| 4 | 0 | 4.850541E-06 | -1.2096654E-06 | -2.8986034E-08 | 1.6417486E-10 |
| 5 | 0 | -1.4179706E-04 | -1.2463577E-06 | -1.6206553E-08 | 1.9092893E-10 |
| 6 | 0 | -1.2747392E-04 | -1.0039121E-06 | 1.0187453E-08 | -1.7909059E-11 |
| 7 | 0 | -3.5017847E-04 | -8.7598411E-06 | 1.9675551E-07 | -2.7924194E-08 |
| 8 | 0 | -2.4506721E-04 | -9.2559332E-06 | 2.9448744E-07 | -2.5936909E-08 |
| 15 | 0 | 1.1469235E-04 | 5.8915653E-07 | -1.1854134E-08 | 1.9541E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.4 | mm | 0.0536 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 22.56 | mm | 0.0902 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 18.95 | mm | 0.0758 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.68 | mm | 0.0987 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 22.78 | mm | 0.0911 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 26.09 | mm | 0.104 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
