# Miniature camera lens, 3 elements, 2.162 mm, f/2.44

- lens: US11366291B2/embodiment-1
- source: US11366291B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.162
- f_number: 2.44
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 3 elements and 6 aspheric surfaces. The focal length is 2.162 mm at f/2.44, with a half field
of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.044 | air | stop in the patent, stop |
| 2 | 1.196 | 0.491 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -3.235 | 0.261 | air | 2 in the patent, asphere |
| 4 | -0.665 | 0.231 | 1.6449 / 22.54 | 3 in the patent, element 2, asphere |
| 5 | -1.92 | 0.21 | air | 4 in the patent, asphere |
| 6 | 0.823 | 0.793 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 1.373 | 0.3 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 | 7 in the patent |
| 9 | infinity | 0.372 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.41202 | -5.6227E-02 | -1.1051E+01 | 3.0868E+02 | -5.0421E+03 | 4.8672E+04 | -2.8888E+05 | 1.04E+06 |
| 3 | -0.81263 | -1.0048E+00 | -3.6961E+00 | 1.5157E+02 | -2.5252E+03 | 2.2595E+04 | -1.2045E+05 | 3.8885E+05 |
| 4 | 0.243 | -3.3547E+00 | 3.2317E+01 | -7.3646E+01 | -1.9985E+03 | 3.3393E+04 | -2.4104E+05 | 9.4445E+05 |
| 5 | 5.165 | -4.3506E+00 | 3.7175E+01 | -2.4653E+02 | 1.4382E+03 | -6.1533E+03 | 1.8931E+04 | -3.9438E+04 |
| 6 | -8.2064 | -1.3527E+00 | 5.2548E+00 | -1.5728E+01 | 3.4951E+01 | -5.4439E+01 | 5.6748E+01 | -3.7431E+01 |
| 7 | -0.58478 | -6.6133E-01 | 7.2546E-01 | -6.0733E-01 | 2.0276E-01 | 1.6103E-01 | -2.3901E-01 | 1.305E-01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -2.103E+06 | 1.8518E+06 |
| 3 | -7.0764E+05 | 5.578E+05 |
| 4 | -1.9697E+06 | 1.724E+06 |
| 5 | 4.8373E+04 | -2.5831E+04 |
| 6 | 1.4064E+01 | -2.2861E+00 |
| 7 | -3.5193E-02 | 3.8776E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.162 | mm | 0.00865 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 1.75 | mm | 0.035 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
