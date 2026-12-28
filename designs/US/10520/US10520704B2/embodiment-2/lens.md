# Miniature camera lens, 7 elements, 6.06 mm, f/1.82

- lens: US10520704B2/embodiment-2
- source: US10520704B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.06
- f_number: 1.82
- half_field_deg: 30.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image assembly, image
capturing apparatus and electronic device". It has 7 elements and 12 aspheric surfaces. The focal
length is 6.06 mm at f/1.82, with a half field of 30.3 degrees.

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
- Half field: 30.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6 | 1.89 | 1.545 / 56 | element 1, asphere |
| 2 | 2.524 | 2.448 | air | asphere |
| 3 | -2.55 | 1 | 1.639 / 23.5 | element 2, asphere |
| 4 | -3.85 | 0.1 | air | asphere |
| 5 | 8 | 1.173 | 1.544 / 55.9 | element 3, asphere |
| 6 | -11.204 | 0.48 | air | asphere |
| 7 | infinity | 2.185 | air | stop |
| 8 | 10.536 | 2.594 | 1.534 / 55.9 | element 4, asphere |
| 9 | -7.419 | 0.1 | air | asphere |
| 10 | 18.249 | 3.232 | 1.534 / 55.9 | element 5, asphere |
| 11 | -2.967 | 0.018 | 1.485 / 53.2 | element 6, asphere |
| 12 | -3.816 | 1.68 | 1.639 / 23.5 | element 7, asphere |
| 13 | 17.689 | 2 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 1.102 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.1914 | -1.8404E-03 | -4.0436E-05 | 8.8293E-06 | -1.1203E-07 |
| 2 | -0.25242 | -7.4277E-03 | -5.5985E-04 | 8.6644E-06 | -4.2075E-06 |
| 3 | -3.4607 | -5.8362E-03 | -1.3002E-04 | -4.7227E-05 | 7.2041E-06 |
| 4 | -2.9513 | 3.3273E-03 | -7.032E-04 | 9.5944E-05 | -4.0895E-06 |
| 5 | 3.745 | -7.1915E-03 | 9.111E-04 | -6.8354E-05 | 3.8246E-06 |
| 6 | -6.6418 | -5.3363E-03 | 7.405E-04 | -6.7683E-05 | 5.3963E-06 |
| 8 | 3.3933 | 1.0074E-03 | -2.4153E-05 | 4.7769E-06 | -1.3618E-07 |
| 9 | -8.8169 | -3.0414E-03 | 2.857E-04 | -1.2008E-06 | -2.0303E-07 |
| 10 | -0.43642 | -2.4479E-03 | 1.3761E-05 | 2.0379E-05 | -1.2289E-06 |
| 11 | -5.646 | -6.3455E-03 | -9.2205E-04 | 2.2483E-04 | -1.2449E-05 |
| 12 | -0.98795 | -3.6278E-03 | 1.5999E-04 | 9.3591E-07 | 1.1068E-07 |
| 13 | -99 | -7.1933E-04 | 1.4126E-04 | -9.0504E-06 | 9.2691E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.06 | mm | 0.0242 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.9 | mm | 0.0792 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.9 | mm | 0.135 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.77 | mm | 0.0702 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.59 | mm | 0.0687 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.05 | mm | 0.0404 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.77 | mm | 0.0382 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
