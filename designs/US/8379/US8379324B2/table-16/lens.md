# Miniature camera lens, 5 elements, 4.52 mm, f/2.45

- lens: US8379324B2/table-16
- source: US8379324B2
- example: Table 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.52
- f_number: 2.45
- half_field_deg: 32.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 4.52 mm at f/2.45, with a half field of
32.6 degrees.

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
- Half field: 32.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6223 | 0.761 | 1.544 / 55.9 | element 1, asphere |
| 2 | 19.1939 | 0.074 | air | asphere |
| 3 | infinity | 0.022 | air | stop |
| 4 | 7.2944 | 0.272 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.39373 | 0.541 | air | asphere |
| 6 | -7.962 | 0.315 | 1.634 / 23.8 | element 3, asphere |
| 7 | -78.153 | 0.265 | air | asphere |
| 8 | -22.2029 | 0.979 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.21288 | 0.588 | air | asphere |
| 10 | -1.15024 | 0.335 | 1.544 / 55.9 | element 5, asphere |
| 11 | -11.9474 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.332 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.616641 | 2.09194E-02 | 2.57408E-02 | -3.76497E-02 | 5.21943E-02 | -3.18382E-02 | 8.7993E-03 | 0 |
| 2 | -1 | -2.82463E-02 | 5.82004E-02 | -5.55134E-03 | -7.12587E-02 | 8.13985E-02 | -2.98052E-02 | 0 |
| 4 | -40 | -8.44754E-02 | 1.35747E-01 | -8.27094E-02 | 3.91735E-02 | -9.45931E-02 | 8.44375E-02 | 0 |
| 5 | -1 | -5.66286E-02 | 9.98658E-02 | -9.262E-03 | -7.27534E-02 | 6.97965E-02 | -5.02081E-04 | 0 |
| 6 | -30.8479 | -2.19555E-01 | 3.27024E-02 | -9.91244E-02 | 4.32878E-02 | 1.48318E-02 | 2.50102E-04 | 0 |
| 7 | -1 | -2.08737E-01 | 1.09074E-01 | -1.06581E-01 | 6.97418E-02 | -1.68393E-02 | 2.57519E-03 | 0 |
| 8 | 96.4855 | -1.03421E-01 | 6.41224E-02 | 1.06051E-02 | -1.93391E-02 | 6.34895E-03 | -7.79704E-04 | 0 |
| 9 | -0.735385 | 5.23187E-02 | -1.84533E-02 | 3.26842E-02 | -1.12445E-02 | 1.22385E-03 | -2.45747E-05 | 0 |
| 10 | -1.60695 | 1.1665E-01 | -4.28065E-02 | 7.4324E-03 | -6.83192E-04 | 5.58375E-05 | -2.93506E-06 | 1.23844E-08 |
| 11 | -1 | 2.95461E-02 | -1.49827E-02 | 1.90029E-03 | 1.1198E-05 | -2.10342E-05 | -1.78156E-06 | 4.8249E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.52 | mm | 0.0181 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.21 | mm | 0.0257 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.74 | mm | 0.0459 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.01 | mm | 0.112 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.32 | mm | 0.0186 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.36 | mm | 0.0189 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
