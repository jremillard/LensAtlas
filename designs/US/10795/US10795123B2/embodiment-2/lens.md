# Wide-angle lens, 6 elements, 1.32 mm, f/2.1

- lens: US10795123B2/embodiment-2
- source: US10795123B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.32
- f_number: 2.1
- half_field_deg: 76.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces. The focal
length is 1.32 mm at f/2.1, with a half field of 76.9 degrees.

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
- Half field: 76.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.349 | 1.262 | 1.587 / 61.3 | element 1, asphere |
| 2 | 4.329 | 2.006 | air | asphere |
| 3 | -11.054 | 1.022 | 1.544 / 56 | element 2, asphere |
| 4 | 3.494 | 2.047 | air | asphere |
| 5 | -22.945 | 3.6 | 1.669 / 19.5 | element 3, asphere |
| 6 | -5.59 | 1.641 | air | asphere |
| 7 | infinity | 0.065 | air | stop |
| 8 | 3.298 | 2.476 | 1.544 / 56 | element 4, asphere |
| 9 | -1.133 | 0.03 | 1.485 / 53.2 | element 5, asphere |
| 10 | -1.134 | 0.692 | 1.639 / 23.5 | element 6, asphere |
| 11 | -3.08 | 1.74 | air | asphere |
| 12 | infinity | 0.7 | 1.517 / 64.2 |  |
| 13 | infinity | 1.003 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 4.473 | 1.7965E-04 | -1.5965E-06 | 4.2501E-08 | -2.4147E-10 | 0 |
| 2 | -0.33 | 4.6578E-04 | -2.5709E-05 | -1.2212E-05 | 7.1465E-07 | 0 |
| 3 | -98.979 | 1.2006E-02 | -1.1286E-03 | 7.3309E-05 | -3.3628E-06 | 6.3603E-08 |
| 4 | 0.50713 | 1.967E-02 | -4.9483E-04 | 7.7724E-04 | -5.7737E-05 | -1.4906E-05 |
| 5 | 95.63 | -3.8915E-03 | 2.3199E-04 | -1.5501E-05 | -8.9198E-07 | 0 |
| 6 | 0.23947 | -1.0483E-04 | -2.2288E-04 | 2.1848E-04 | -3.1931E-05 | 0 |
| 8 | -2.971 | 1.4046E-02 | -1.8439E-03 | 3.3785E-03 | -1.2218E-03 | 0 |
| 9 | -0.40967 | -9.6365E-02 | 9.8575E-02 | 1.6837E-02 | -6.5328E-02 | 2.5476E-02 |
| 10 | -0.82539 | -1.2059E-01 | 9.2014E-02 | -3.1057E-02 | -1.7678E-02 | 9.3746E-03 |
| 11 | -1.1547 | -1.4479E-03 | 9.162E-03 | -3.1946E-03 | 5.2352E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.32 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.05 | mm | 0.0644 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.76 | mm | 0.0381 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.2 | mm | 0.0816 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.93 | mm | 0.0154 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.26 | mm | 0.0261 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
