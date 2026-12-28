# Miniature camera lens, 6 elements, 7.29 mm, f/2.25

- lens: US10627603B2/embodiment-3
- source: US10627603B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.29
- f_number: 2.25
- half_field_deg: 21.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 7.29 mm at f/2.25, with a half field of 21.6 degrees.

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
- Half field: 21.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.164 | 0.746 | 1.544 / 55.9 | element 1, asphere |
| 2 | 5.789 | 0.389 | air | asphere |
| 3 | infinity | -0.193 | air | stop |
| 4 | 11.991 | 0.493 | 1.544 / 55.9 | element 2, asphere |
| 5 | -8.316 | 0.128 | air | asphere |
| 6 | 5.289 | 0.307 | 1.669 / 19.5 | element 3, asphere |
| 7 | 2.4 | 2.177 | air | asphere |
| 8 | 15.842 | 0.631 | 1.639 / 23.5 | element 4, asphere |
| 9 | 9.495 | 0.346 | air | asphere |
| 10 | -14.093 | 0.23 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.969 | 0.154 | air | asphere |
| 12 | 4.422 | 0.658 | 1.669 / 19.5 | element 6, asphere |
| 13 | 15.972 | 0.35 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.387 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.086122 | -1.5239E-03 | 4.9279E-04 | 1.1462E-04 | 4.0637E-05 | 3.5074E-05 | 0 | 0 |
| 2 | -9.335 | 2.6303E-03 | 1.0439E-02 | -1.0354E-03 | 2.1796E-04 | 2.1874E-04 | 0 | 0 |
| 4 | 51.713 | -1.5169E-03 | 1.641E-02 | -7.882E-03 | 2.6631E-03 | -2.9534E-04 | 2.5524E-05 | 0 |
| 5 | -20.837 | 1.6656E-02 | -7.0469E-03 | 2.8092E-03 | -8.9614E-04 | 3.6459E-04 | -4.0259E-05 | 0 |
| 6 | -90 | 2.2979E-02 | -6.7694E-02 | 7.847E-02 | -4.7471E-02 | 1.598E-02 | -2.3259E-03 | 0 |
| 7 | -1.8161 | -4.5561E-02 | 2.5848E-02 | 5.4182E-03 | -5.3288E-03 | 1.8472E-03 | 0 | 0 |
| 8 | 90 | -2.6423E-02 | -4.3673E-02 | 2.9082E-02 | -1.3396E-02 | 2.0597E-03 | 0 | 0 |
| 9 | -17.305 | -2.4937E-02 | -2.4341E-02 | -4.5467E-03 | 1.2492E-02 | -6.1062E-03 | 1.1957E-03 | -7.7985E-05 |
| 10 | 50.006 | -1.9264E-01 | 1.3337E-01 | -9.5552E-02 | 5.599E-02 | -1.994E-02 | 3.6077E-03 | -2.5258E-04 |
| 11 | -27.698 | -1.2236E-01 | 6.8148E-02 | -2.7161E-02 | 7.9942E-03 | -1.6574E-03 | 2.0081E-04 | -1.024E-05 |
| 12 | 0.93268 | -1.0128E-01 | 7.2767E-02 | -4.2154E-02 | 1.2802E-02 | -2.0314E-03 | 1.6177E-04 | -5.1307E-06 |
| 13 | -9.9579 | -9.3145E-02 | 6.2649E-02 | -2.941E-02 | 7.2751E-03 | -9.1178E-04 | 5.3008E-05 | -1.028E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.29 | mm | 0.0292 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.93 | mm | 0.0474 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.11 | mm | 0.0729 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.86 | mm | 0.0549 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -38.61 | mm | 0.309 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.49 | mm | 0.0359 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.94 | mm | 0.0715 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
