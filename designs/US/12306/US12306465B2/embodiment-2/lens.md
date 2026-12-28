# Miniature camera lens, 5 elements, 6.41 mm, f/1.32

- lens: US12306465B2/embodiment-2
- source: US12306465B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.41
- f_number: 1.32
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly and
head-mounted device". It has 5 elements and 10 aspheric surfaces. The focal length is 6.41 mm at
f/1.32, with a half field of 25 degrees.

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
- Half field: 25.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.06 | air | stop |
| 2 | 9.4417 | 2.251 | 1.544 / 56 | element 1, asphere |
| 3 | -67.3738 | 1.034 | air | asphere |
| 4 | -2.8426 | 1.449 | 1.686 / 18.4 | element 2, asphere |
| 5 | -4.12 | 0.355 | air | asphere |
| 6 | 3.8918 | 2.9 | 1.744 / 44.8 | element 3, asphere |
| 7 | -7.3899 | 0.13 | air | asphere |
| 8 | -3.8342 | 1.232 | 1.66 / 20.4 | element 4, asphere |
| 9 | -4.8804 | 0.305 | air | asphere |
| 10 | -2.9066 | 0.5 | 1.669 / 19.5 | element 5, asphere |
| 11 | -13.8845 | 0.936 | air | asphere |
| 12 | infinity | 1.553 | 1.517 / 64.2 |  |
| 13 | infinity | 0.279 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.269465 | -2.60023E-03 | -2.22426E-04 | 1.41756E-05 | -2.90722E-06 | 0 | 0 |
| 3 | -50 | -4.85442E-03 | -3.96751E-04 | -1.97815E-05 | 3.1264E-06 | 0 | 0 |
| 4 | -0.407134 | 1.32763E-02 | -1.8277E-03 | 1.24765E-04 | 8.9433E-08 | 0 | 0 |
| 5 | -3.23567 | -1.18168E-03 | -2.10877E-04 | 2.15218E-05 | -5.83658E-07 | 0 | 0 |
| 6 | -0.755472 | -3.32218E-03 | 1.00965E-04 | -1.11426E-05 | 2.67597E-07 | 0 | 0 |
| 7 | -4.27335 | 1.25562E-03 | -2.42892E-05 | -6.75155E-06 | 2.49787E-07 | 0 | 0 |
| 8 | -9.93159 | 4.742E-03 | -1.1076E-04 | -1.36755E-05 | -5.95415E-08 | 3.89677E-08 | 0 |
| 9 | -24.8707 | 4.871E-03 | -4.24343E-05 | -1.8818E-05 | -1.08326E-06 | 1.04657E-07 | 0 |
| 10 | -7.28358 | 2.88877E-03 | 3.99758E-04 | -8.34473E-06 | -1.44277E-06 | -6.47163E-08 | 5.0824E-09 |
| 11 | -50 | 1.91976E-02 | -1.54631E-03 | 1.326E-04 | 8.91826E-06 | -2.31736E-06 | 9.10358E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.41 | mm | 0.0256 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 15.38 | mm | 0.123 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -24.81 | mm | 0.198 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.85 | mm | 0.0308 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -50.97 | mm | 0.408 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
