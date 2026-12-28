# Miniature camera lens, 6 elements, 3.76 mm, f/1.85

- lens: US10241305B2/embodiment-1
- source: US10241305B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.76
- f_number: 1.85
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.76 mm at f/1.85, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.388 | air | stop |
| 2 | 1.577 | 0.508 | 1.545 / 56.1 | element 1, asphere |
| 3 | 3.951 | 0.197 | air | asphere |
| 4 | 2.409 | 0.22 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.797 | 0.23 | air | asphere |
| 6 | infinity | 0.038 | air |  |
| 7 | 6.826 | 0.55 | 1.544 / 56 | element 3, asphere |
| 8 | -2.697 | 0.059 | air | asphere |
| 9 | -2.351 | 0.367 | 1.671 / 19.3 | element 4, asphere |
| 10 | -7.985 | 0.287 | air | asphere |
| 11 | 5.917 | 0.624 | 1.671 / 19.3 | element 5, asphere |
| 12 | -2.79 | 0.214 | air | asphere |
| 13 | infinity | 0.35 | 1.633 / 23.4 | element 6, asphere |
| 14 | 1.302 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.341 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.79167 | -2.4452E-02 | -1.0117E-02 | 9.5075E-03 | -2.4953E-02 | 1.7657E-02 | -6.8207E-03 | 0 |
| 3 | -15.123 | -7.3917E-02 | 8.5589E-02 | -3.8619E-02 | 2.6333E-02 | -2.8356E-02 | 1.4325E-02 | 0 |
| 4 | -36.926 | -3.1279E-02 | -4.8528E-01 | 1.3388E+00 | -1.6299E+00 | 9.8794E-01 | -2.5707E-01 | 0 |
| 5 | -13.315 | 4.7394E-03 | -3.0258E-01 | 9.1181E-01 | -1.0304E+00 | 5.6721E-01 | -1.1929E-01 | 0 |
| 7 | 21.076 | -3.9712E-02 | -8.8807E-02 | -2.6025E-02 | 1.9852E-01 | -2.2649E-01 | 9.4615E-02 | 0 |
| 8 | -1.2915 | 2.1109E-01 | -8.6419E-01 | 1.3344E+00 | -9.938E-01 | 3.1436E-01 | -2.7511E-02 | 0 |
| 9 | -0.050039 | 1.8937E-01 | -7.7389E-01 | 1.4297E+00 | -1.0596E+00 | 2.0562E-01 | 1.2297E-01 | -5.1565E-02 |
| 10 | -12.079 | -6.612E-02 | -2.6857E-01 | 6.8946E-01 | -7.4247E-01 | 4.5588E-01 | -1.5022E-01 | 2.0155E-02 |
| 11 | 1.3494 | 1.5539E-02 | -2.35E-01 | 1.4487E-01 | 9.1386E-03 | -6.1091E-02 | 2.7448E-02 | -3.5487E-03 |
| 12 | -18.082 | 1.7415E-01 | -3.8659E-01 | 2.7403E-01 | -1.0925E-01 | 2.9679E-02 | -5.1938E-03 | 4.1376E-04 |
| 13 | -1 | -2.4517E-01 | -5.5432E-02 | 1.0919E-01 | -2.9272E-02 | -6.4748E-04 | 1.1894E-03 | -1.2219E-04 |
| 14 | -7.5094 | -2.0283E-01 | 1.1709E-01 | -4.2121E-02 | 9.7667E-03 | -1.4748E-03 | 1.2967E-04 | -4.8162E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.76 | mm | 0.015 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.48 | mm | 0.0358 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.87 | mm | 0.103 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.63 | mm | 0.029 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.91 | mm | 0.0233 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.06 | mm | 0.0165 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
