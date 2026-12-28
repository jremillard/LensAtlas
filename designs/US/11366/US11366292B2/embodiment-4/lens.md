# Miniature camera lens, 3 elements, 2.174 mm, f/2.41

- lens: US11366292B2/embodiment-4
- source: US11366292B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.174
- f_number: 2.41
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 3 elements and 6 aspheric surfaces. The focal length is 2.174 mm at f/2.41, with a half field of
38.9 degrees.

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
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.462 | air | stop in the patent, stop |
| 2 | 2.11 | 0.519 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -1.76 | 0.38 | air | 2 in the patent, asphere |
| 4 | -0.748 | 0.311 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | -1.761 | 0.221 | air | 4 in the patent, asphere |
| 6 | 0.792 | 0.732 | 1.5346 / 55.69 | 5 in the patent, element 3, asphere |
| 7 | 1.069 | 0.3 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 | 7 in the patent |
| 9 | infinity | 0.408 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -80.051 | 1.0253E+00 | -1.2071E+01 | 7.9198E+01 | -2.8371E+02 | -6.6075E+01 | 4.7762E+03 | -1.8436E+04 |
| 3 | -84.755 | -2.4274E+00 | 2.3775E+01 | -2.4405E+02 | 1.7258E+03 | -8.0857E+03 | 2.6275E+04 | -6.3545E+04 |
| 4 | -6.1492 | -3.171E+00 | 3.6993E+01 | -4.0616E+02 | 3.5507E+03 | -2.1096E+04 | 8.246E+04 | -2.0394E+05 |
| 5 | -98.687 | -3.9189E+00 | 2.911E+01 | -1.5534E+02 | 5.96E+02 | -1.4212E+03 | 1.7784E+03 | -3.9481E+02 |
| 6 | -8.4477 | -4.7576E-01 | 9.9562E-01 | -1.3953E+00 | 1.273E+00 | -7.3628E-01 | 2.6357E-01 | -5.5969E-02 |
| 7 | -1.9102 | -5.8852E-01 | 8.5765E-01 | -9.6316E-01 | 7.8665E-01 | -4.5654E-01 | 1.7977E-01 | -4.5059E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 3.0368E+04 | -1.8963E+04 |
| 3 | 1.07E+05 | -8.5595E+04 |
| 4 | 2.9025E+05 | -1.8183E+05 |
| 5 | -1.5212E+03 | 1.222E+03 |
| 6 | 6.4176E-03 | -3.0539E-04 |
| 7 | 6.4241E-03 | -3.9541E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.174 | mm | 0.0087 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.9 deg | 1.814 | mm | 0.0363 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
