# Miniature camera lens, 5 elements, 3.996 mm, f/2.06

- lens: US9823439B2/example-4
- source: US9823439B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.996
- f_number: 2.06
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.996 mm at f/2.06, with a half field of 38.8 degrees.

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
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.33 | air | stop |
| 2 | 1.389 | 0.623 | 1.5438 / 55.57 | element 1, asphere |
| 3 | 4.228 | 0.045 | air | asphere |
| 4 | 16.387 | 0.21 | 1.6499 / 21.53 | element 2, asphere |
| 5 | 5.684 | 0.443 | air | asphere |
| 6 | -29.317 | 0.269 | 1.5348 / 55.66 | element 3, asphere |
| 7 | -300 | 0.553 | air | asphere |
| 8 | 30.528 | 0.579 | 1.5438 / 55.57 | element 4, asphere |
| 9 | -1.833 | 0.291 | air | asphere |
| 10 | -21.203 | 0.425 | 1.5348 / 55.66 | element 5, asphere |
| 11 | 1.354 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.561 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.074 | 3.669E-02 | 8.608E-02 | -2.121E-01 | 3.025E-01 | -2.132E-01 | 1.884E-02 | 0 |
| 3 | 0 | -2.176E-01 | -4.573E-01 | 2.315E+00 | -3.884E+00 | 3.213E+00 | -1.325E+00 | 2.033E-01 |
| 4 | 0 | -2.298E-01 | -1.711E-01 | 2.579E+00 | -5.677E+00 | 6.113E+00 | -3.259E+00 | 6.814E-01 |
| 5 | -3.597 | -2.663E-02 | 2.063E-01 | 6.038E-01 | -1.334E+00 | 1.755E-01 | 1.845E+00 | -1.176E+00 |
| 6 | 0 | -2.511E-01 | -1.408E-01 | 4.578E-01 | -5.571E-01 | -1.836E-01 | 8.593E-01 | -3.382E-01 |
| 7 | 0 | -2.448E-01 | 1.722E-01 | -8.51E-01 | 2.154E+00 | -2.893E+00 | 2.012E+00 | -5.385E-01 |
| 8 | 30.37 | 1.072E-01 | -8.508E-02 | -3.766E-02 | 6.257E-02 | -3.956E-02 | 1.239E-02 | -1.448E-03 |
| 9 | -8.406 | 1.704E-01 | -7.184E-02 | -2.608E-02 | 2.688E-02 | -7.899E-03 | 9.167E-04 | -2.685E-05 |
| 10 | 0 | -5.379E-02 | -6.595E-02 | 7.353E-02 | -2.837E-02 | 5.391E-03 | -5.098E-04 | 1.923E-05 |
| 11 | -6.775 | -9.37E-02 | 3.061E-02 | -8.226E-03 | 1.588E-03 | -1.78E-04 | 8.359E-06 | -1.446E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.996 | mm | 0.016 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.8 deg | 3.261 | mm | 0.0652 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
