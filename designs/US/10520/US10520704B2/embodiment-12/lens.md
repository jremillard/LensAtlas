# Miniature camera lens, 6 elements, 4.88 mm, f/1.78

- lens: US10520704B2/embodiment-12
- source: US10520704B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.88
- f_number: 1.78
- half_field_deg: 34.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image assembly, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.88 mm at f/1.78, with a half field of 34.1 degrees.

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
- Half field: 34.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.299 | 1.2 | 1.757 / 47.7 | element 1, asphere |
| 2 | -7.883 | 2.505 | air | asphere |
| 3 | -3.525 | 1.226 | 1.671 / 19.5 | element 2, asphere |
| 4 | -10.573 | 0.601 | air | asphere |
| 5 | -17.064 | 1.265 | 1.671 / 19.5 | element 3, asphere |
| 6 | -6.471 | -0.214 | air | asphere |
| 7 | infinity | 0.537 | air | stop |
| 8 | 8.892 | 1.164 | 1.534 / 55.9 | element 4, asphere |
| 9 | -21.513 | 2.488 | air | asphere |
| 10 | 5.258 | 3.199 | 1.534 / 55.9 | element 5, asphere |
| 11 | -2.109 | 0.266 | air | asphere |
| 12 | -1.427 | 1.863 | 1.671 / 19.5 | element 6, asphere |
| 13 | -3.646 | 1.2 | air | asphere |
| 14 | infinity | 0.55 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.959 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -17.107 | 1.5024E-03 | -8.8326E-05 | 0 | 0 |
| 2 | -28.834 | 2.6197E-03 | -1.3293E-04 | 0 | 0 |
| 3 | -3.9109 | -1.6668E-03 | 1.9844E-04 | 0 | 0 |
| 4 | 2.5543 | 3.979E-03 | 1.294E-04 | 0 | 0 |
| 5 | 20.128 | 1.9931E-03 | 1.3055E-04 | 0 | 0 |
| 6 | -1.5737 | 5.7013E-04 | 9.9084E-05 | 0 | 0 |
| 8 | -2.8111 | -4.554E-03 | 3.5578E-04 | -7.0152E-06 | 0 |
| 9 | 10.758 | -6.0893E-03 | 4.0626E-04 | -5.003E-06 | 0 |
| 10 | 0.33229 | -2.8395E-03 | 2.8835E-05 | 1.5714E-05 | -8.5978E-07 |
| 11 | -6.9719 | -9.3717E-03 | 8.7802E-04 | -2.2775E-05 | -6.1383E-08 |
| 12 | -3.8211 | 3.1338E-03 | -9.1677E-04 | 9.195E-05 | -2.8073E-06 |
| 13 | -6.574 | 1.972E-02 | -1.87E-03 | 4.8947E-05 | 2.1161E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.88 | mm | 0.0195 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -61.48 | mm | 0.492 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.48 | mm | 0.0678 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.83 | mm | 0.119 | printed | TABLE-US-00033 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.94 | mm | 0.0955 | printed | TABLE-US-00033 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.32 | mm | 0.0266 | printed | TABLE-US-00033 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.27 | mm | 0.0422 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
