# Miniature camera lens, 6 elements, 3.81 mm, f/1.69

- lens: US11262533B2/embodiment-1
- source: US11262533B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.81
- f_number: 1.69
- half_field_deg: 38.02
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.81 mm at f/1.69, with a half field of
38.02 degrees.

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
- Half field: 38.015 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.437 | air | stop in the patent, stop |
| 2 | 1.633 | 0.595 | 1.5467 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 3.814 | 0.146 | air | 2 in the patent, asphere |
| 4 | 4.962 | 0.23 | 1.6686 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 3.433 | 0.26 | air | 4 in the patent, asphere |
| 6 | 7.033 | 0.468 | 1.5467 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -11.728 | 0.221 | air | 6 in the patent, asphere |
| 8 | -7.983 | 0.457 | 1.6422 / 23.83 | 7 in the patent, element 4, asphere |
| 9 | -59.355 | 0.237 | air | 8 in the patent, asphere |
| 10 | 8.024 | 0.662 | 1.5467 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -1.305 | 0.234 | air | 10 in the patent, asphere |
| 12 | -2.56 | 0.3 | 1.5375 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 1.394 | 0.47 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.383 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.16109 | 9.0785E-03 | -2.6213E-02 | 1.6533E-01 | -5.1316E-01 | 9.6023E-01 | -1.1009E+00 | 7.5678E-01 |
| 3 | -1.6964 | -4.1922E-02 | 3.2356E-02 | -1.5974E-01 | 4.8396E-01 | -9.4016E-01 | 1.1421E+00 | -8.3818E-01 |
| 4 | 8.1057 | -1.3436E-01 | 6.0235E-02 | -7.5668E-02 | 1.9904E-01 | -2.1664E-01 | 3.4297E-02 | 1.5755E-01 |
| 5 | 5.8076 | -1.1122E-01 | -4.4786E-03 | 4.2854E-01 | -1.9684E+00 | 5.5086E+00 | -9.3617E+00 | 9.5093E+00 |
| 6 | -53.301 | -4.6844E-02 | -1.1637E-01 | 3.8469E-01 | -1.8445E+00 | 5.1217E+00 | -8.8361E+00 | 9.071E+00 |
| 7 | 96.505 | -9.0624E-02 | -1.1934E-01 | 2.131E-01 | -6.2933E-01 | 1.0786E+00 | -1.049E+00 | 6.0764E-01 |
| 8 | 24.095 | -1.3385E-01 | 6.139E-02 | -4.8696E-01 | 1.7351E+00 | -3.751E+00 | 5.0643E+00 | -3.9717E+00 |
| 9 | -75.089 | -1.3112E-01 | 2.9048E-02 | -5.0956E-03 | 4.2401E-02 | -7.9338E-02 | 8.6936E-02 | -5.1193E-02 |
| 10 | 23.39 | -6.2997E-02 | 3.1122E-02 | -1.7644E-01 | 3.7166E-01 | -4.2174E-01 | 2.8809E-01 | -1.2189E-01 |
| 11 | -8.3039 | -9.9582E-02 | 2.0943E-01 | -4.0064E-01 | 4.7645E-01 | -3.2196E-01 | 1.2474E-01 | -2.7502E-02 |
| 12 | -4.0692 | -1.1595E-01 | -7.4203E-02 | 1.6303E-01 | -1.069E-01 | 3.9462E-02 | -8.9766E-03 | 1.2432E-03 |
| 13 | -8.3324 | -1.4771E-01 | 1.1866E-01 | -7.1682E-02 | 3.1684E-02 | -1.0035E-02 | 2.1664E-03 | -2.9837E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -2.8618E-01 | 4.5311E-02 |
| 3 | 3.3713E-01 | -5.6445E-02 |
| 4 | -1.4993E-01 | 4.5033E-02 |
| 5 | -5.319E+00 | 1.2655E+00 |
| 6 | -5.0714E+00 | 1.1836E+00 |
| 7 | -1.9865E-01 | 2.6281E-02 |
| 8 | 1.6512E+00 | -2.8338E-01 |
| 9 | 1.4924E-02 | -1.7043E-03 |
| 10 | 2.9159E-02 | -2.9571E-03 |
| 11 | 3.205E-03 | -1.529E-04 |
| 12 | -9.5987E-05 | 3.1619E-06 |
| 13 | 2.341E-05 | -7.9039E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.0152 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.015 deg | 2.911 | mm | 0.0582 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Index: the patent says that the index is at the d line, but 3 of the 5 materials are known glasses
  or plastics that have this index at the e line (546.1 nm), and 1 fits the d line. So the line
  named in the patent is probably wrong. It is kept here as printed.
