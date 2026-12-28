# Wide-angle lens, 7 elements, 3.564 mm, f/1.2

- lens: US9971127B2/embodiment-2
- source: US9971127B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.564
- f_number: 1.2
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 4 aspheric surfaces. The focal length is 3.564 mm at f/1.2,
with a half field of 100 degrees.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.26661295 | 7.298 | 1.723 / 37.96 | element 1 |
| 2 | 12.80057917 | 8.737 | air |  |
| 3 | -47.01547062 | 2.713 | 1.54 / 59.46 | element 2 |
| 4 | 10.96331907 | 4.87 | air |  |
| 5 | -49.73416268 | 13.867 | 2.003 / 19.32 | element 3 |
| 6 | -24.82210772 | 14.233 | air |  |
| 7 | infinity | -1.398 | air | stop |
| 8 | 12.66765795 | 3.491 | 1.565 / 58 | element 4, asphere |
| 9 | -17.92107944 | 3.21 | air | asphere |
| 10 | -37.35459919 | 0.786 | 2.003 / 19.32 | element 5 |
| 11 | 15.61403391 | 3.269 | air |  |
| 12 | 28.43288407 | 6.271 | 1.497 / 81.61 | element 6 |
| 13 | -13.36462224 | 0.05 | air |  |
| 14 | 9.405612213 | 10 | 1.565 / 58 | element 7, asphere |
| 15 | 36.44028077 | 1.3 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.999 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -2.087497 | 6.74305E-05 | -1.015201E-07 | -2.069615E-09 | 3.483293E-12 |
| 9 | -9.006424 | -8.398295E-05 | 1.769062E-06 | -2.620873E-08 | 1.829963E-10 |
| 14 | -0.3596676 | 2.582157E-05 | 8.225359E-07 | -7.975991E-09 | 1.339976E-10 |
| 15 | -25.01625 | 6.675425E-04 | -4.72393E-06 | 4.032167E-07 | -2.321706E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5645 | mm | 0.0143 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -21.885 | mm | 0.175 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.148877 | mm | 0.129 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 38.256 | mm | 0.306 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.658275 | mm | 0.109 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.8 | mm | 0.0864 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 19.20995 | mm | 0.154 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 19.728466 | mm | 0.158 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated 38.6369), `f_element5` (calculated -10.8974): element
  focal lengths are computed at the 555 nm reference wavelength, the printed indices are d-line
  values (about 0.9% difference for high-dispersion glass).
