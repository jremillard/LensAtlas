# Miniature camera lens, 3 elements, 3.3 mm, f/2.8

- lens: US8743486B2/embodiment-5
- source: US8743486B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: 2.8
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 3 elements and 6 aspheric surfaces. The focal length is 3.3 mm at f/2.8, with a half
field of 31 degrees.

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
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.285 | 0.533 | 1.566 / 61.1 | element 1, asphere |
| 2 | 5.487 | 0.05 | air | asphere |
| 3 | infinity | 0.586 | air | stop |
| 4 | 2.963 | 0.3 | 1.544 / 55.9 | element 2, asphere |
| 5 | 2.905 | 0.246 | air | asphere |
| 6 | -6.969 | 1.5 | 1.65 / 21.4 | element 3, asphere |
| 7 | 4.301 | 0.2 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.171 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.40889 | -1.6026E-02 | 3.9549E-02 | -1.8814E-01 | -1.4624E-01 | 8.3796E-01 | -9.0424E-01 |
| 2 | 5 | -5.5143E-02 | -1.1392E-01 | 1.4303E-02 | 2.969E-01 | -1.2189E+00 | 3.8979E-01 |
| 4 | -20 | -1.9045E-01 | 1.514E-01 | -5.5467E-01 | 2.421E-01 | 7.8006E-02 | -1.4776E+00 |
| 5 | -20 | -3.1535E-01 | 1.7695E-01 | -2.4023E-01 | -1.5992E-01 | -1.8752E-01 | -4.4441E-01 |
| 6 | 50 | -3.4277E-01 | -7.2008E-04 | -4.4333E-01 | 5.6095E-01 | 3.0095E-01 | -2.051E+00 |
| 7 | 1.4798 | -7.5788E-02 | -1.3851E-03 | -1.514E-03 | 9.6256E-05 | 3.1423E-04 | -6.5898E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.84 | mm | 0.0227 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 332.05 | mm | 2.66 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.89 | mm | 0.0311 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
