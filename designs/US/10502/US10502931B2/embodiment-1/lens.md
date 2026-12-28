# Miniature camera lens, 7 elements, 3.81 mm, f/1.9

- lens: US10502931B2/embodiment-1
- source: US10502931B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.81
- f_number: 1.9
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image picking-up system,
image capturing apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The
focal length is 3.81 mm at f/1.9, with a half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.283 | 0.18 | 1.544 / 55.9 | element 1, asphere |
| 2 | 16.035 | 0.05 | air | asphere |
| 3 | 2.235 | 0.3 | 1.544 / 55.9 | element 2, asphere |
| 4 | 2.166 | 0.219 | air | asphere |
| 5 | infinity | 0.055 | air | stop |
| 6 | 2.383 | 0.596 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.582 | 0.08 | air | asphere |
| 8 | -21.121 | 0.265 | 1.639 / 23.5 | element 4, asphere |
| 9 | 3.002 | 0.31 | air | asphere |
| 10 | 4.19 | 0.32 | 1.66 / 20.3 | element 5, asphere |
| 11 | 4.022 | 0.379 | air | asphere |
| 12 | -11.08 | 0.824 | 1.544 / 55.9 | element 6, asphere |
| 13 | -0.975 | 0.05 | air | asphere |
| 14 | 2.635 | 0.452 | 1.544 / 55.9 | element 7, asphere |
| 15 | 0.73 | 0.6 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.674 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -38.688 | -1.8249E-03 | -3.803E-04 | 5.9441E-04 | 0 | 0 | 0 |
| 2 | -89.995 | 4.7532E-03 | 9.8005E-04 | 2.479E-04 | 0 | 0 | 0 |
| 3 | -0.8284 | -4.397E-02 | 8.3308E-03 | -1.1061E-03 | -3.4057E-03 | 0 | 0 |
| 4 | -1.8164 | -9.2947E-02 | 7.5693E-03 | -5.6829E-04 | 0 | 0 | 0 |
| 6 | -6.9901 | 9.8867E-03 | -5.7936E-02 | 1.5673E-03 | 4.6677E-03 | 0 | 0 |
| 7 | -90 | 2.5072E-03 | -1.9479E-01 | 1.6789E-01 | -5.0443E-02 | 0 | 0 |
| 8 | -2.2701 | 1.4231E-01 | -4.2336E-01 | 4.5434E-01 | -2.212E-01 | 4.0731E-02 | 0 |
| 9 | 3.348 | 2.3617E-03 | -1.1317E-01 | 1.0805E-01 | -5.8864E-02 | 1.0836E-02 | 0 |
| 10 | -89.999 | -2.7311E-02 | -3.735E-02 | 3.8364E-03 | 1.4951E-02 | -4.4595E-03 | 0 |
| 11 | -34.298 | -7.9757E-02 | 3.221E-02 | -2.0946E-02 | -1.4362E-02 | 2.1429E-02 | -5.3452E-03 |
| 12 | 14.223 | 5.0135E-02 | -1.0749E-01 | 1.152E-01 | -7.3828E-02 | 2.6171E-02 | -3.8358E-03 |
| 13 | -5.5083 | -1.0616E-01 | 7.5379E-02 | -4.8551E-02 | 2.9403E-02 | -8.4596E-03 | 8.5223E-04 |
| 14 | -0.26367 | -2.4029E-01 | 8.7684E-02 | -1.7693E-02 | 1.388E-03 | 1.3904E-04 | -2.3838E-05 |
| 15 | -4.3582 | -9.5276E-02 | 3.7811E-02 | -1.0694E-02 | 1.8312E-03 | -1.7761E-04 | 7.5531E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.0152 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 52.11 | mm | 0.417 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 247.85 | mm | 1.98 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -624.29 | mm | 4.99 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.91 | mm | 0.0153 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.02 | mm | 0.0162 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated 242.481): nearly afocal element, printed 247.85 is
  within the sensitivity to the rounded radii (calc 242.5).
