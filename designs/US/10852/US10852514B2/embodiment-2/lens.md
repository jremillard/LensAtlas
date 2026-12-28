# Miniature camera lens, 5 elements, 4.48 mm, f/1.9

- lens: US10852514B2/embodiment-2
- source: US10852514B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.48
- f_number: 1.9
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 4.48 mm at f/1.9, with a half field of 38.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 480 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.43 | air | stop |
| 2 | 1.74 | 0.692 | 1.545 / 56.1 | element 1, asphere |
| 3 | 10.612 | 0.163 | air | asphere |
| 4 | -33.99 | 0.216 | 1.669 / 19.4 | element 2, asphere |
| 5 | 6.537 | 0.212 | air | asphere |
| 6 | infinity | 0.211 | air |  |
| 7 | -134.073 | 0.491 | 1.566 / 37.4 | element 3, asphere |
| 8 | 231.146 | 0.471 | air | asphere |
| 9 | -55.149 | 0.636 | 1.544 / 56 | element 4, asphere |
| 10 | -2.807 | 1.179 | air | asphere |
| 11 | -13.373 | 0.477 | 1.544 / 56 | element 5, asphere |
| 12 | 2.231 | 0.3 | air | asphere |
| 13 | infinity | 0.12 | 1.517 / 64.2 |  |
| 14 | infinity | 0.236 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.71775 | 1.8386E-02 | -7.0724E-03 | 3.4601E-02 | -5.4735E-02 | 3.997E-02 | -1.221E-02 | 0 |
| 3 | 31.769 | -3.1524E-02 | 1.477E-02 | 1.3451E-02 | -3.2279E-02 | 1.8999E-02 | -5.6219E-03 | 0 |
| 4 | 90 | -1.7432E-02 | 1.2829E-01 | -9.9203E-02 | 3.4163E-02 | 7.0552E-03 | -6.2903E-03 | 0 |
| 5 | 33.463 | -2.6925E-03 | 1.0433E-01 | -3.647E-02 | -4.3305E-02 | 5.726E-02 | -1.1755E-02 | 0 |
| 7 | -99 | -1.307E-01 | 1.0634E-01 | -2.7536E-01 | 4.2075E-01 | -3.5048E-01 | 1.2345E-01 | 0 |
| 8 | -99 | -1.0658E-01 | 1.4215E-02 | -1.1186E-02 | -5.0784E-03 | 1.7292E-02 | -1.24E-02 | 3.585E-03 |
| 9 | -99 | -4.0515E-02 | 6.9621E-04 | -4.5513E-02 | 7.2396E-02 | -7.312E-02 | 4.5656E-02 | -1.6041E-02 |
| 10 | -13.095 | -6.9723E-02 | 4.3824E-02 | -4.8392E-02 | 4.2891E-02 | -2.9229E-02 | 1.3454E-02 | -3.6281E-03 |
| 11 | -1.6512 | -1.3319E-01 | 6.4546E-02 | -2.3457E-02 | 7.3317E-03 | -1.7043E-03 | 2.6661E-04 | -2.6155E-05 |
| 12 | -9.5247 | -5.2082E-02 | 1.9048E-02 | -4.8621E-03 | 7.5002E-04 | -5.0821E-05 | -2.9302E-06 | 8.1754E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 2.927E-03 | -2.1712E-04 |
| 10 | 5.09E-04 | -2.8503E-05 |
| 11 | 1.4451E-06 | -3.4187E-08 |
| 12 | -5.6423E-08 | 1.3549E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.48 | mm | 0.0179 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.72 | mm | 0.0298 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.18 | mm | 0.0654 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -149.83 | mm | 1.2 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.41 | mm | 0.0433 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.48 | mm | 0.0278 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
