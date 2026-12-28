# Miniature camera lens, 3 elements, 1.33 mm, f/2.4

- lens: US8724239B2/embodiment-3
- source: US8724239B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.33
- f_number: 2.4
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Optical lens system for image
taking". It has 3 elements and 6 aspheric surfaces. The focal length is 1.33 mm at f/2.4, with a
half field of 42 degrees.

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
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.4935 | 0.24 | 1.583 / 30.2 | element 1, asphere |
| 2 | 81.3008 | 0.141 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | -43.352 | 0.692 | 1.53 / 55.8 | element 2, asphere |
| 5 | -0.49058 | 0.05 | air | asphere |
| 6 | 1.20876 | 0.24 | 1.607 / 26.6 | element 3, asphere |
| 7 | 0.58316 | 0.5 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 |  |
| 9 | infinity | 0.391 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.22575E+00 | -3.51642E-01 | -3.96555E+00 | 2.34719E+01 | -8.58867E+01 | 8.66176E+01 | 0 |
| 2 | -1 | 3.33711E+00 | -6.41164E-01 | 5.09961E+01 | 4.58943E+01 | -2.08712E+00 | 0 | 0 |
| 4 | -1 | 1.25278E+00 | -6.24923E-01 | -2.29488E+01 | 4.29831E+01 | -2.03117E+00 | 0 | 0 |
| 5 | -0.783817 | 6.2442E-02 | 1.06416E+00 | -1.26835E+01 | 2.50566E+01 | -2.08332E+01 | -2.31759E+01 | 0 |
| 6 | -28.1389 | -6.84838E-01 | -2.3981E+00 | 5.29625E+00 | -1.45595E+00 | -8.81483E+01 | -1.0268E+01 | 1.62863E+02 |
| 7 | -1.06371 | -3.15407E+00 | 1.02325E+01 | -3.09869E+01 | 5.71396E+01 | -5.564E+01 | 1.62487E+01 | 8.31871E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.33 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.3 | mm | 0.0824 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.93 | mm | 0.00744 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.17 | mm | 0.0174 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
