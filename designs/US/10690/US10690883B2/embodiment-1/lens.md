# Wide-angle lens, 5 elements, 3.04 mm, f/1.6

- lens: US10690883B2/embodiment-1
- source: US10690883B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.04
- f_number: 1.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.04 mm at f/1.6,
with a half field of 50 degrees.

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
- Half field: 50.001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.01438621 | 0.75 | 1.514 / 56.8 | element 1, asphere |
| 2 | 2.040696375 | 3.602 | air | asphere |
| 3 | infinity | -0.412 | air | stop |
| 4 | 2.45222384 | 0.895 | 1.565 / 58 | element 2, asphere |
| 5 | 6.705898264 | 0.561 | air | asphere |
| 6 | 16.39663088 | 0.932 | 1.565 / 58 | element 3, asphere |
| 7 | -6.073735083 | 0.656 | air | asphere |
| 8 | 4.421363446 | 1.816 | 1.565 / 58 | element 4, asphere |
| 9 | -2.387933519 | 0.405 | air | asphere |
| 10 | -1.646639396 | 0.645 | 1.65 / 21.4 | element 5, asphere |
| 11 | 23.53222697 | 0.1 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.412 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.1882119 | 7.686381E-04 | 4.630306E-04 | 3.178966E-05 | -1.773597E-05 | 1.620619E-06 | -4.916041E-08 |
| 2 | -1.927558 | 3.070422E-02 | -3.565153E-03 | 2.062259E-03 | -1.571117E-04 | -4.694004E-05 | 7.39998E-06 |
| 4 | -6.483417 | 5.439775E-02 | -7.980567E-03 | -3.537039E-04 | 2.844845E-03 | -1.025049E-03 | 1.913679E-04 |
| 5 | 17.66123 | 7.241691E-03 | -8.359563E-03 | 1.30343E-02 | -6.95535E-03 | 1.366262E-03 | 3.588298E-04 |
| 6 | -50 | -2.985209E-02 | -7.175713E-03 | 4.284107E-03 | -5.492349E-03 | 1.232072E-03 | -4.107269E-04 |
| 7 | -35.44648 | -6.315366E-02 | 6.03804E-03 | 4.674156E-03 | -8.031117E-03 | 3.319791E-03 | -5.356799E-04 |
| 8 | -31.67522 | -1.903506E-03 | -1.806837E-03 | -1.670355E-03 | 4.791024E-04 | -5.594125E-05 | 3.704401E-07 |
| 9 | -2.470764 | -2.346908E-04 | 2.481207E-03 | -5.862277E-04 | -1.955029E-04 | 1.880941E-05 | 1.132586E-06 |
| 10 | -1.570351 | -4.250059E-04 | -1.591781E-04 | -3.752177E-05 | -9.210114E-05 | -1.101797E-05 | 3.53632E-06 |
| 11 | 49.28899 | -4.625703E-03 | -7.108872E-04 | 3.429244E-05 | 2.887298E-06 | 3.684628E-07 | -4.741322E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.03968 | mm | 0.0122 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.24529 | mm | 0.074 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.33819 | mm | 0.0507 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.93877 | mm | 0.0635 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.02394 | mm | 0.0242 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.32439 | mm | 0.0186 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -2.34397): focal lengths are computed at the patent's
  555 nm reference wavelength, the table indices are d-line; at the 555 nm index the element gives
  the printed value.
