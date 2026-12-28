# Miniature camera lens, 6 elements, 5.865 mm, f/1.6

- lens: US9784990B2/embodiment-6
- source: US9784990B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.865
- f_number: 1.6
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 5.865 mm at
f/1.6, with a half field of 40 degrees.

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
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.01 | air | stop |
| 2 | 7.415294123 | 0.98 | 1.522 / 56.4 | element 1, asphere |
| 3 | 8.09319088 | 0 | air | asphere |
| 4 | infinity | 0.221 | air |  |
| 5 | 5.66634217 | 1.563 | 1.544 / 55.96 | element 2, asphere |
| 6 | -11.09480586 | 0.927 | air | asphere |
| 7 | -1.717630262 | 0.5 | 1.642 / 22.47 | element 3, asphere |
| 8 | -2.910968551 | 0.03 | air | asphere |
| 9 | -17.86380269 | 1.451 | 1.544 / 55.96 | element 4, asphere |
| 10 | -3.653819316 | 0.025 | air | asphere |
| 11 | 3.324994761 | 0.629 | 1.642 / 22.47 | element 5, asphere |
| 12 | 8.531738704 | 0.03 | air | asphere |
| 13 | 4.158484856 | 0.735 | 1.642 / 22.47 | element 6, asphere |
| 14 | 2.086629934 | 1.288 | air | asphere |
| 15 | infinity | 0.2 | 1.517 / 64.13 |  |
| 16 | infinity | 1.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.564355 | -7.038659E-03 | -3.121781E-05 | -8.807667E-05 | -5.969774E-05 | 3.017221E-06 | 4.30145E-06 | -1.030206E-06 |
| 3 | 0.00000000007602 | -3.412654E-02 | 2.565804E-03 | -1.53671E-03 | 6.517718E-04 | -1.318713E-04 | 1.19167E-05 | -4.962808E-07 |
| 5 | 0.0000004690128 | -2.826543E-02 | -6.368931E-04 | 2.19937E-04 | -5.260127E-04 | 3.054776E-04 | -6.551663E-05 | 4.66626E-06 |
| 6 | -38.53899 | -1.463575E-02 | -1.678404E-03 | -6.447841E-04 | 3.425155E-04 | -4.597253E-05 | 5.867509E-07 | 1.720163E-07 |
| 7 | -0.6447823 | 6.1249E-03 | 4.883579E-03 | -1.552079E-03 | 5.244909E-04 | -1.130668E-04 | 1.293203E-05 | -5.408195E-07 |
| 8 | -0.6206438 | 9.43379E-03 | -2.587088E-03 | 2.050712E-03 | -6.810266E-04 | 1.06988E-04 | -8.193522E-06 | 2.522622E-07 |
| 9 | -5.31021 | 2.705841E-02 | -1.132676E-02 | 3.095691E-03 | -5.54089E-04 | 5.536016E-05 | -2.723375E-06 | 5.112022E-08 |
| 10 | -0.7207911 | 1.673737E-02 | -7.368828E-03 | 2.294498E-03 | -3.946628E-04 | 3.750065E-05 | -1.849829E-06 | 3.818065E-08 |
| 11 | -1.912912 | -4.474499E-03 | -4.768722E-03 | 1.594205E-03 | -2.543423E-04 | 2.261875E-05 | -1.053786E-06 | 1.982533E-08 |
| 12 | 3.407383 | 2.517171E-02 | -1.101951E-02 | 2.333761E-03 | -3.113201E-04 | 2.464584E-05 | -1.028293E-06 | 1.721031E-08 |
| 13 | 0 | 1.839988E-02 | -8.188872E-03 | 1.526968E-03 | -1.932188E-04 | 1.422273E-05 | -5.269318E-07 | 7.44333E-09 |
| 14 | -1.09224 | -1.955608E-02 | 2.490384E-03 | -3.97304E-04 | 3.998842E-05 | -2.270287E-06 | 6.849812E-08 | -8.6175E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.865 | mm | 0.0235 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 113.017 | mm | 0.904 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.106 | mm | 0.0568 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.745 | mm | 0.062 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.123 | mm | 0.065 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.031 | mm | 0.0642 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.515 | mm | 0.0601 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated 8.10371): element of n=1.642 gives 8.104 vs printed
  8.031 (0.9%); fits an index at 555 nm, not the listed one.
