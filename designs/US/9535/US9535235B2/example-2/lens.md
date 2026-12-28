# Miniature camera lens, 5 elements, 3.05 mm, f/2

- lens: US9535235B2/example-2
- source: US9535235B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.05
- f_number: 2
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of six optical
elements". It has 5 elements and 12 aspheric surfaces. The focal length is 3.05 mm at f/2, with a
half field of 36.9 degrees.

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
- Half field: 36.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.219 | air | stop |
| 2 | 1.304 | 0.47 | 1.544 / 55.57 | element 1, asphere |
| 3 | 33.081 | 0.055 | air | asphere |
| 4 | 5.178 | 0.185 | 1.635 / 23.97 | element 2, asphere |
| 5 | 1.885 | 0.317 | air | asphere |
| 6 | infinity | 0.397 | 1.535 / 56.16 | asphere |
| 7 | infinity | 0.268 | air | asphere |
| 8 | -4.076 | 0.399 | 1.544 / 55.57 | element 3, asphere |
| 9 | -0.797 | 0.05 | air | asphere |
| 10 | 2.54 | 0.258 | 1.535 / 56.16 | element 4, asphere |
| 11 | 0.888 | 0.332 | air | asphere |
| 12 | -2.171 | 0.202 | 1.535 / 56.16 | element 5, asphere |
| 13 | -88.093 | 0.1 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.492 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 1.431 | -1.016E-01 | 8.903E-02 | -8.77E-01 | 9.986E-01 | 9.41E-01 | -2.89E+00 |
| 3 | 0 | -3.916E-01 | 2.164E+00 | -7.462E+00 | 1.754E+01 | -2.541E+01 | 1.497E+01 |
| 4 | 0 | -6.684E-01 | 3.741E+00 | -1.169E+01 | 2.431E+01 | -3.322E+01 | 2.011E+01 |
| 5 | -14.09 | -1.013E-01 | 1.666E+00 | -4.07E+00 | 6.173E+00 | -7.179E+00 | 4.51E+00 |
| 6 | 0 | -2.703E-01 | 3.019E-01 | -3.316E-01 | 9.248E-01 | -7.408E-01 | 0 |
| 7 | 0 | -2.68E-01 | 1.447E-01 | -2.566E-01 | 2.359E-01 | 0 | 0 |
| 8 | 0 | 3.336E-02 | -1.512E-01 | 1.434E-02 | 5.448E-02 | -5.099E-02 | 0 |
| 9 | -5.272 | -2.024E-01 | 2.455E-01 | -1.758E-01 | 1.31E-01 | -5.52E-02 | 5.401E-03 |
| 10 | 0 | -3.903E-01 | 1.141E-01 | 1.663E-02 | -1.117E-02 | 1.583E-03 | -4.543E-04 |
| 11 | -8.223 | -2.001E-01 | 1.024E-01 | -4.089E-02 | 1.211E-02 | -2.867E-03 | 3.292E-04 |
| 12 | 0 | 9.784E-02 | -1.582E-02 | 1.074E-04 | 3.785E-04 | 0 | 0 |
| 13 | 0 | -3.858E-02 | 6.108E-03 | 8.148E-04 | -2.85E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.05 | mm | 0.0122 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.73 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.9 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
