# Miniature camera lens, 6 elements, 5.75 mm, f/1.5

- lens: US9977224B2/embodiment-2
- source: US9977224B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.75
- f_number: 1.5
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 5.75 mm at f/1.5, with a half field of 24 degrees.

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
- Half field: 24.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.071 | 1.759 | 1.545 / 56 | element 1, asphere |
| 2 | -5.479 | 0.117 | air | asphere |
| 3 | infinity | 0.035 | air | stop |
| 4 | -2.708 | 0.175 | 1.671 / 19.5 | element 2, asphere |
| 5 | -7.118 | 0.051 | air | asphere |
| 6 | 4.159 | 0.342 | 1.535 / 55.8 | element 3, asphere |
| 7 | 2.693 | 0.971 | air | asphere |
| 8 | 59.577 | 0.22 | 1.671 / 19.5 | element 4, asphere |
| 9 | 19.596 | 0.08 | air | asphere |
| 10 | -8.075 | 0.438 | 1.535 / 55.8 | element 5, asphere |
| 11 | 10.282 | 0.09 | air | asphere |
| 12 | 5.078 | 0.771 | 1.671 / 19.5 | element 6, asphere |
| 13 | 5.75 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.425 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.1052 | 1.3724E-02 | -1.8086E-03 | 1.1716E-03 | -1.1601E-04 | -3.4833E-05 | 0 | 0 |
| 2 | 6.281 | 8.7611E-02 | -5.2441E-02 | 1.9064E-02 | -3.7219E-03 | 3.148E-04 | 0 | 0 |
| 4 | -22.955 | 2.3258E-01 | -2.0858E-01 | 9.7512E-02 | -2.113E-02 | 1.802E-03 | 0 | 0 |
| 5 | 0.81165 | 3.6599E-01 | -2.2855E-01 | 2.4594E-02 | 3.75E-02 | -7.9553E-03 | 0 | 0 |
| 6 | -73.611 | 1.8303E-01 | -4.7103E-02 | -8.679E-02 | 7.3768E-02 | -1.4003E-02 | -4.0795E-04 | 0 |
| 7 | -19.149 | 7.2903E-02 | 2.8313E-04 | -5.5405E-02 | 3.9495E-02 | -9.7164E-03 | 0 | 0 |
| 8 | 90 | -1.5262E-01 | 5.8495E-02 | -1.3748E-01 | 1.4137E-01 | -9.8514E-02 | 1.9012E-02 | 5.4173E-03 |
| 9 | -90 | -2.9146E-01 | 3.1012E-01 | -3.3466E-01 | 2.5535E-01 | -1.1269E-01 | 2.1501E-02 | 1.6089E-05 |
| 10 | -18.93 | -1.8761E-01 | 2.3019E-01 | -2.2415E-01 | 1.7453E-01 | -7.7923E-02 | 1.3478E-02 | 0 |
| 11 | 1.6677 | -2.6878E-02 | -1.7264E-02 | 2.4479E-02 | -1.3402E-02 | 3.3993E-03 | -3.4839E-04 | 0 |
| 12 | -15.018 | -8.07E-02 | -2.247E-03 | 4.2119E-02 | -2.7334E-02 | 8.032E-03 | -1.1457E-03 | 6.3286E-05 |
| 13 | 4.9481 | -9.1967E-02 | 2.939E-02 | -1.4276E-02 | 7.0421E-03 | -2.1909E-03 | 3.4772E-04 | -2.1861E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.75 | mm | 0.023 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.01 | mm | 0.0241 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.62 | mm | 0.053 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -15.54 | mm | 0.124 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -43.63 | mm | 0.349 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.39 | mm | 0.0671 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 44.36 | mm | 0.355 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
