# Miniature camera lens, 5 elements, 3.873 mm

- lens: US9599791B2/example-2
- source: US9599791B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.873
- f_number: 2.6
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device
provided with the same". It has 5 elements and 10 aspheric surfaces. The focal length is 3.873 mm.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.38523 | 0.402 | 1.54488 / 54.87 | element 1, asphere |
| 2 | 78.20209 | 0.03 | air | asphere |
| 3 | infinity | 0.123 | air | stop |
| 4 | -2.8456 | 0.201 | 1.63351 / 23.63 | element 2, asphere |
| 5 | -647.01733 | 0.349 | air | asphere |
| 6 | -399.82529 | 0.415 | 1.54468 / 54.87 | element 3, asphere |
| 7 | -14.82878 | 0.41 | air | asphere |
| 8 | -3.71689 | 0.933 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.08574 | 0.538 | air | asphere |
| 10 | -2.33594 | 0.205 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 2.07912 | 0.704 | air | asphere |
| 12 | infinity | 0.221 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.148 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|
| 1 | -1.56989038 | 1.6024195E-01 | -5.7139834E-01 | 2.1256196E+00 | -3.929936E+00 | 3.7207938E+00 | -1.4046761E+00 |
| 2 | -4.7490908 | 1.415556E-02 | 1.9479007E-01 | -1.0302837E+00 | 2.3428763E+00 | -2.4748994E+00 | 9.7516168E-01 |
| 4 | -19.340017 | 1.2210374E-01 | -3.4912636E-01 | 1.3567632E+00 | -2.6825252E+00 | 2.4770995E+00 | -8.1187251E-01 |
| 5 | -10.9648431 | 2.4607213E-01 | -7.3472295E-01 | 2.2044235E+00 | -3.2341436E+00 | 1.9603623E+00 | -1.2898062E-01 |
| 6 | -0.83211666 | -2.5353501E-01 | -9.625125E-02 | 3.3872388E-01 | -7.0218712E-01 | 4.2299704E-01 | -8.3666042E-02 |
| 7 | 1.1691855 | -1.0567999E-01 | -3.2645781E-01 | 7.3213891E-01 | -9.2383164E-01 | 5.3052728E-01 | -9.383052E-02 |
| 8 | 8.5292769 | 1.0468312E-01 | -7.0940791E-01 | 1.9236509E+00 | -2.5402383E+00 | 1.6686923E+00 | -4.3268064E-01 |
| 9 | -1.00004210439 | 1.5888689E-01 | -1.3462654E-01 | 2.3782569E-01 | -3.8795888E-01 | 3.0093923E-01 | -8.5165832E-02 |
| 10 | -4.3569942 | -7.3412083E-06 | 7.4678412E-02 | -2.0829489E-01 | 1.6060268E-01 | -5.3465095E-02 | 7.6412862E-03 |
| 11 | -9.2184324 | -1.8642261E-01 | 2.8003792E-01 | -2.6255676E-01 | 1.4735754E-01 | -4.7054717E-02 | 6.5915996E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.873 | mm | 0.0155 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.998 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
