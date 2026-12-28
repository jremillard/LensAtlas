# Miniature camera lens, 6 elements, 4.91 mm, f/1.75

- lens: US10520704B2/embodiment-13
- source: US10520704B2
- example: Embodiment 13, TABLE-US-00036 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.91
- f_number: 1.75
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image assembly, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.91 mm at f/1.75, with a half field of 34 degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.685 | 2.188 | 1.883 / 40.8 | element 1, asphere |
| 2 | -6.436 | 1.759 | air | asphere |
| 3 | -4.613 | 1.2 | 1.671 / 19.5 | element 2, asphere |
| 4 | -29.55 | 0.577 | air | asphere |
| 5 | -7.098 | 1.342 | 1.671 / 19.5 | element 3, asphere |
| 6 | -4.554 | -0.5 | air | asphere |
| 7 | infinity | 0.892 | air | stop |
| 8 | -35.286 | 1.604 | 1.534 / 55.9 | element 4, asphere |
| 9 | -6.39 | 2.597 | air | asphere |
| 10 | 4.284 | 3.285 | 1.534 / 55.9 | element 5, asphere |
| 11 | -2.67 | 0.234 | air | asphere |
| 12 | -1.613 | 1.086 | 1.671 / 19.5 | element 6, asphere |
| 13 | -5.253 | 2 | air | asphere |
| 14 | infinity | 0.55 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.489 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -7.2836 | 1.2146E-03 | -7.5021E-05 | 1.9047E-06 | 0 |
| 2 | -8.6845 | 1.601E-03 | -1.5249E-04 | 5.3292E-06 | 0 |
| 3 | -9.0513 | -2.612E-03 | 2.5919E-04 | 3.1332E-05 | 0 |
| 4 | 59.745 | 4.4887E-03 | 6.2599E-04 | 7.0534E-05 | 0 |
| 5 | 9.3818 | -3.4946E-03 | 1.4167E-03 | -8.257E-05 | 0 |
| 6 | 0.015863 | -9.4626E-04 | 4.7852E-04 | -5.0379E-05 | 0 |
| 8 | 99 | -3.9721E-03 | 1.6255E-04 | -4.4131E-06 | 0 |
| 9 | 2.5704 | -7.3677E-03 | 3.7219E-04 | -1.473E-05 | 0 |
| 10 | -0.077425 | -4.0832E-03 | -2.8585E-05 | 2.1573E-05 | -1.1332E-06 |
| 11 | -7.9331 | -8.2878E-03 | 7.9719E-04 | -2.8435E-05 | 2.4806E-07 |
| 12 | -4.0841 | 4.0676E-03 | -1.0176E-03 | 9.1439E-05 | -2.6786E-06 |
| 13 | -30.253 | 1.8357E-02 | -2.1162E-03 | 1.1719E-04 | -1.2573E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.91 | mm | 0.0196 | printed | TABLE-US-00036 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 150.78 | mm | 1.21 | printed | TABLE-US-00036 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.31 | mm | 0.0665 | printed | TABLE-US-00036 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.63 | mm | 0.125 | printed | TABLE-US-00036 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.34 | mm | 0.115 | printed | TABLE-US-00036 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.69 | mm | 0.0295 | printed | TABLE-US-00036 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.94 | mm | 0.0315 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
