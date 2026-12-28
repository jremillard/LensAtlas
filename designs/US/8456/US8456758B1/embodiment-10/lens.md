# Miniature camera lens, 5 elements, 2.98 mm, f/2.45

- lens: US8456758B1/embodiment-10
- source: US8456758B1
- example: Embodiment 10, TABLE-US-00036 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.98
- f_number: 2.45
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.98 mm at f/2.45, with a half field
of 36.5 degrees.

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
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.23136 | 0.468 | 1.543 / 56.5 | element 1, asphere |
| 2 | -9.7422 | 0.014 | air | asphere |
| 3 | infinity | 0.076 | air | stop |
| 4 | -2.55924 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 9.4534 | 0.178 | air | asphere |
| 6 | 2.52423 | 0.245 | 1.614 / 25.6 | element 3, asphere |
| 7 | 2.78774 | 0.211 | air | asphere |
| 8 | 89.2857 | 0.713 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.00958 | 0.318 | air | asphere |
| 10 | -1.44763 | 0.28 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.83679 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.177 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -7.67605 | 4.34742E-01 | -6.1791E-01 | 2.57107E-01 | 1.64841E-01 | -5.19247E-01 | -3.31397E-01 |
| 2 | -39.4233 | -1.88741E-02 | -7.25105E-02 | -3.94765E-01 | 1.30743E+00 | -3.04363E+00 | 2.22909E+00 |
| 4 | -46.6803 | 8.27492E-02 | 5.3571E-01 | -4.8744E-01 | -2.92923E+00 | 7.91998E+00 | -4.23424E+00 |
| 5 | -50 | 2.40187E-01 | 2.16984E-01 | 3.98168E-01 | -2.0908E+00 | 2.84704E+00 | 5.61992E-01 |
| 6 | -32.0915 | -4.01465E-01 | -5.45704E-02 | 1.42087E-02 | 7.31722E-01 | 3.66418E-01 | 0 |
| 7 | -29.9407 | -2.82143E-01 | -2.05511E-01 | 3.54853E-01 | -7.51677E-02 | 3.45534E-01 | 0 |
| 8 | -50 | 3.41736E-02 | 1.64702E-01 | -8.38759E-01 | 1.45471E+00 | -1.12455E+00 | 3.21212E-01 |
| 9 | -4.73699 | -1.21789E-01 | 3.63698E-01 | -4.4482E-01 | 3.16763E-01 | -1.22883E-01 | 8.96277E-03 |
| 10 | -4.58074 | -1.44216E-01 | -6.0078E-02 | 4.09543E-02 | -4.25106E-03 | -5.37366E-04 | 1.40382E-04 |
| 11 | -17.2104 | -1.13158E-01 | 4.86159E-02 | -2.13113E-02 | 6.89815E-03 | -1.47422E-03 | 1.97952E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.98 | mm | 0.0119 | printed | TABLE-US-00036 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.04 | mm | 0.0163 | printed | TABLE-US-00036 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.12 | mm | 0.025 | printed | TABLE-US-00036 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 32.12 | mm | 0.257 | printed | TABLE-US-00036 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.84 | mm | 0.0147 | printed | TABLE-US-00036 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.44 | mm | 0.0115 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
