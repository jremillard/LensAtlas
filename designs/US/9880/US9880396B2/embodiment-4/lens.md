# Wide-angle lens, 6 elements, 3.46 mm, f/1.6

- lens: US9880396B2/embodiment-4
- source: US9880396B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.46
- f_number: 1.6
- half_field_deg: 69.82
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 6 elements and 2 aspheric surfaces. The focal length is 3.46 mm at f/1.6,
with a half field of 69.82 degrees.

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
- Half field: 69.823 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 169.9384 | 10 | 1.565 / 58 | element 1, conic |
| 2 | 15.51325 | 11.02325 | air |  |
| 3 | -46.3357 | 3.107437 | 1.565 / 58 | element 2 |
| 4 | 18.39906 | 23.19827 | air |  |
| 5 | infinity | 10 | 1.607 / 26.6 | element 3 |
| 6 | -32.3452 | 34.62396 | air |  |
| 7 | infinity | 2.545372 | air | stop |
| 8 | 14.77181 | 5.039759 | 1.53 / 55.8 | element 4, asphere |
| 9 | -11.699 | 0.066204 | air |  |
| 10 | -11.6036 | 5.208305 | 1.65 / 21.4 | element 5 |
| 11 | -55.3321 | 6.267005 | air |  |
| 12 | 9.94388 | 9.412328 | 1.565 / 58 | element 6 |
| 13 | 18.95158 | 1.2 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | 1.487488 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 16.792694 | 0 | 0 | 0 | 0 |
| 8 | -0.04392 | -1.27048E-06 | -1.65016E-07 | 8.20343E-09 | -9.91702E-11 |
| 13 | 16.605182 | 5.28732E-04 | -1.10341E-05 | 1.21485E-06 | -1.77062E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.46 | mm | 0.0138 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -30.843 | mm | 0.247 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -22.8393 | mm | 0.183 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 52.9136 | mm | 0.423 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.1467 | mm | 0.105 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -23.5099 | mm | 0.188 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 26.787 | mm | 0.214 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -23.7008): patent's element focal length is at the 555
  nm reference; the printed index 1.65 is the d-line value.
