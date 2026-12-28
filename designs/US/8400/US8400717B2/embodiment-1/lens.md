# Camera lens, 4 elements, 4.7 mm, f/2.8

- lens: US8400717B2/embodiment-1
- source: US8400717B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: 2.8
- half_field_deg: 31.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for taking image".
It has 4 elements and 4 aspheric surfaces. The focal length is 4.7 mm at f/2.8, with a half field of
31.1 degrees.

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
- Half field: 31.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.115 | air | stop |
| 2 | 2.381 | 1.34 | 1.62 / 60.3 | element 1 |
| 3 | -4.0963 | 0.01 | air |  |
| 4 | -4.0859 | 0.35 | 1.755 / 27.5 | element 2 |
| 5 | 16.5417 | 0.682 | air |  |
| 6 | -1.4902 | 0.459 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.75099 | 0.371 | air | asphere |
| 8 | 2.02859 | 1.073 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.71714 | 1 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.298 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | -0.392007 | 6.46101E-03 | -1.76921E-01 | 2.35715E-01 | -6.47792E-02 | 0 | 0 | 0 |
| 7 | 0.1864 | -1.55466E-01 | 1.056E-01 | -4.94953E-02 | 5.17115E-02 | -1.25433E-02 | 0 | 0 |
| 8 | -8.75113 | -1.51858E-01 | 5.25948E-02 | -2.50754E-03 | -3.45672E-03 | 4.74671E-04 | 0 | 0 |
| 9 | -4.7908 | -8.02035E-02 | 2.19041E-02 | -3.69414E-03 | 2.31689E-04 | -3.07399E-06 | 3.01992E-07 | -1.22359E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.64 | mm | 0.0211 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.31 | mm | 0.0345 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -48.42 | mm | 0.387 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 96.02 | mm | 0.768 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
