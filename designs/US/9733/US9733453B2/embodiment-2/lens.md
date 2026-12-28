# Miniature camera lens, 6 elements, 4.1 mm, f/2.28

- lens: US9733453B2/embodiment-2
- source: US9733453B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1
- f_number: 2.28
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing device, and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.1 mm at f/2.28, with a half field of 38.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.273 | air | stop |
| 2 | 1.588 | 0.526 | 1.544 / 55.9 | element 1, asphere |
| 3 | 8.559 | 0.087 | air | asphere |
| 4 | 3.579 | 0.26 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.053 | 0.417 | air | asphere |
| 6 | -7.649 | 0.422 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.836 | 0.04 | air | asphere |
| 8 | 100 | 0.28 | 1.544 / 55.9 | element 4, asphere |
| 9 | 15.161 | 0.339 | air | asphere |
| 10 | -1.022 | 0.28 | 1.65 / 21.4 | element 5, asphere |
| 11 | -1.353 | 0.14 | air | asphere |
| 12 | 1.639 | 0.982 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.54 | 0.55 | air | asphere |
| 14 | infinity | 0.183 | 1.517 / 64.2 |  |
| 15 | infinity | 0.526 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.016796 | 5.2509E-03 | 3.7251E-03 | -3.0059E-03 | 1.292E-03 | 3.3335E-03 | -5.64383E-03 | 0 |
| 3 | -30 | -6.0541E-02 | 8.0994E-02 | -6.4321E-02 | 1.766E-02 | 1.5172E-02 | -1.58654E-02 | 0 |
| 4 | -8.8579 | -1.0272E-01 | 1.1809E-01 | -4.9414E-02 | -3.6747E-02 | 6.4754E-02 | -2.52473E-02 | 0 |
| 5 | -5.1744 | 2.3206E-02 | 4.1835E-02 | 3.7705E-02 | -7.0872E-02 | 6.0922E-02 | 3.34424E-03 | 0 |
| 6 | -23.561 | -2.3496E-02 | -5.2821E-02 | 7.9653E-02 | -9.342E-02 | 6.9484E-02 | 0 | 0 |
| 7 | -1.2975 | -2.4413E-02 | -4.3946E-02 | 1.5648E-02 | 4.4518E-03 | 1.3371E-02 | 0 | 0 |
| 8 | -30 | -9.9209E-02 | -1.2426E-02 | 1.0115E-04 | 4.9664E-03 | 4.9529E-03 | 3.1699E-03 | -7.0718E-03 |
| 9 | -1 | -7.6957E-02 | -9.33E-04 | 8.3727E-03 | 1.8768E-03 | -2.8641E-03 | 8.5286E-05 | 0 |
| 10 | -5.3021 | -3.1285E-02 | 1.2759E-03 | 2.7806E-02 | -9.5256E-03 | 2.2363E-04 | 3.2621E-04 | -7.2793E-05 |
| 11 | -1.0882 | 8.0519E-02 | -2.5065E-02 | 1.0912E-02 | 2.2738E-03 | -7.3463E-04 | -4.1517E-04 | 9.2219E-05 |
| 12 | -12.884 | -9.4714E-02 | 4.053E-02 | -2.0735E-02 | 8.2539E-03 | -1.8288E-03 | 2.0551E-04 | -9.2819E-06 |
| 13 | -6.9522 | -4.4798E-02 | 1.3103E-02 | -4.4092E-03 | 9.7971E-04 | -1.3552E-04 | 1.0562E-05 | -3.5436E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.49 | mm | 0.0279 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.94 | mm | 0.0635 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.04 | mm | 0.0643 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -32.88 | mm | 0.263 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.68 | mm | 0.0774 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 19.39 | mm | 0.155 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
