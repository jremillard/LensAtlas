# Miniature camera lens, 5 elements, 3.945 mm, f/2.4

- lens: US9329363B2/example-6
- source: US9329363B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.945
- f_number: 2.4
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.945 mm at f/2.4, with a half field of 37.9 degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.053 | air | stop |
| 2 | 1.93932 | 0.697 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -3.6011 | 0.1 | air | asphere |
| 4 | -9.17717 | 0.322 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 3.7372 | 0.594 | air | asphere |
| 6 | -1.85854 | 0.65 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -0.82018 | 0.1 | air | asphere |
| 8 | -4.93076 | 0.332 | 1.63351 / 23.63 | element 4, asphere |
| 9 | -8.82684 | 0.108 | air | asphere |
| 10 | 10.81961 | 0.25 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.14012 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.838 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|
| 2 | -9.7739282 | 2.3706634E-02 | 6.9036818E-01 | -2.2720787E+00 | 3.1618825E+00 | -2.2150636E+00 | 5.0479132E-01 |
| 3 | 6.9280189 | -3.8663853E-02 | 4.0415448E-01 | -2.7569314E+00 | 5.7636455E+00 | -5.3165853E+00 | 1.8363667E+00 |
| 4 | 18.30731 | 4.9038551E-02 | 1.460187E-01 | -1.2241953E+00 | 2.1161395E+00 | -1.4335151E+00 | 4.1663336E-01 |
| 5 | -21.000009 | 1.7836924E-01 | -2.3863464E-01 | 5.7783123E-01 | -9.7400428E-01 | 7.4069802E-01 | -1.391003E-01 |
| 6 | -2.8468914 | -8.9579429E-02 | -3.063225E-02 | 5.2167558E-01 | -7.648106E-01 | 5.2632734E-01 | -1.6886279E-01 |
| 7 | -3.5915349 | -2.538493E-01 | 2.4533223E-01 | 8.4894622E-02 | -2.7766162E-01 | 2.7028017E-01 | -9.5801957E-02 |
| 8 | -21.000008 | 1.6337874E-01 | -3.1965842E-01 | 4.0936633E-01 | -3.3786679E-01 | 1.4568983E-01 | -2.4574969E-02 |
| 9 | 8.7523433 | 1.7474633E-02 | -1.5267353E-01 | 3.2051313E-01 | -2.8081844E-01 | 1.1116018E-01 | -1.6374009E-02 |
| 10 | 15.008291 | -1.4892748E-01 | -8.7562546E-02 | 3.1093648E-01 | -2.2888442E-01 | 7.309942E-02 | -8.9269026E-03 |
| 11 | -5.6510976 | -2.9951508E-01 | 3.4696055E-01 | -1.8441479E-01 | 4.7268696E-02 | -3.9234996E-03 | -3.3412097E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.945 | mm | 0.0158 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.476 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
