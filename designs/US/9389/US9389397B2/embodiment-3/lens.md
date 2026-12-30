# Miniature camera lens, 6 elements, 4.571 mm, f/1.8

- lens: US9389397B2/embodiment-3
- source: US9389397B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.571
- f_number: 1.8
- half_field_deg: 40
- wavelength_um: 0.555
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.571 mm at
f/1.8, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.555 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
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
| 1 | infinity | -0.37782 | air | stop |
| 2 | 2.38739 | 0.546934 | 1.565 / 58 | element 1, asphere |
| 3 | 41.62105 | 0.123417 | air | asphere |
| 4 | 5.35768 | 0.23 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.93729 | 0.742554 | air | asphere |
| 6 | -6.03048 | 0.201679 | 1.65 / 21.4 | element 3, asphere |
| 7 | -15.1044 | 0.222624 | air | asphere |
| 8 | 4.5665 | 0.735224 | 1.565 / 58 | element 4, asphere |
| 9 | 3.97988 | 0.358686 | air | asphere |
| 10 | 4.04449 | 1.176546 | 1.565 / 58 | element 5, asphere |
| 11 | -1.85066 | 0.510832 | air | asphere |
| 12 | -2.85482 | 0.429356 | 1.53 / 55.8 | element 6, asphere |
| 13 | 2.45754 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.320111 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.691218 | 1.92155E-02 | 1.09922E-03 | 9.48316E-05 | 3.69343E-06 | 0 | 0 |
| 3 | 7.005724 | 4.02625E-03 | 1.16981E-03 | -1.42171E-03 | 4.4191E-04 | 0 | 0 |
| 4 | 10.777799 | -4.27409E-02 | 1.40113E-02 | -5.72602E-03 | 7.01429E-04 | 0 | 0 |
| 5 | -11.1837 | 1.39587E-02 | -1.25346E-02 | 7.09896E-03 | -3.3618E-03 | 0 | 0 |
| 6 | 7.60619 | -3.4427E-02 | -2.60086E-02 | 8.15697E-03 | -7.671E-04 | 0 | 0 |
| 7 | 50 | -5.06902E-02 | 4.43437E-03 | -2.05814E-03 | 3.13508E-03 | 0 | 0 |
| 8 | -50 | -2.04996E-02 | 2.34922E-03 | -2.01359E-05 | -1.86406E-05 | 0 | 0 |
| 9 | -49.02411 | -3.01805E-02 | 1.23606E-03 | -8.41138E-04 | 8.56861E-05 | 0 | 0 |
| 10 | -40.387297 | -3.34541E-03 | -9.0918E-04 | 1.3272E-04 | -6.0943E-05 | 1.04686E-05 | -9.36491E-07 |
| 11 | -2.728548 | 4.80156E-03 | 6.64625E-05 | 4.37731E-05 | 7.78775E-06 | 2.83124E-06 | -5.72942E-07 |
| 12 | -1.48407 | -3.12555E-03 | -2.52466E-03 | 1.30158E-04 | 5.39594E-05 | 4.2278E-06 | -9.45852E-07 |
| 13 | -9.896071 | -1.13563E-02 | 3.79742E-04 | -2.06218E-05 | -4.90125E-08 | 3.48566E-08 | -6.36169E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.57103 | mm | 0.0183 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.44609 | mm | 0.0356 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.6013 | mm | 0.0848 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -15.4513 | mm | 0.124 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -100 | mm | 0.8 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.41449 | mm | 0.0193 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.41591 | mm | 0.0193 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 40 deg | 3.913 | mm | 0.0783 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms, wavelength.
- **Doubtful value** `f_element3` (calculated -15.58): printed -15.4513, the table's element gives
  -15.58.
- Surface 6, A6 and surface 12, A14 are used with a minus sign, which the text does not show. With a
  plus sign the light spot is 300 and 13 times larger.
