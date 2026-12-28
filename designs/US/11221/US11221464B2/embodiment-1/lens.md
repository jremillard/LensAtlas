# Miniature camera lens, 6 elements, 3.605 mm, f/2.05

- lens: US11221464B2/embodiment-1
- source: US11221464B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.605
- f_number: 2.05
- half_field_deg: 41.97
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.605 mm at f/2.05, with a half field
of 41.97 degrees.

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
- Half field: 41.97 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 1.941 | 0.328 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 2.268 | 0.115 | air | 2 in the patent, asphere |
| 4 | 5.757 | 0.439 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -2.581 | 0.03 | air | 4 in the patent, asphere |
| 6 | 2.304 | 0.274 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 1.428 | 0.443 | air | 6 in the patent, asphere |
| 8 | -18.5 | 0.246 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | 27.292 | 0.214 | air | 8 in the patent, asphere |
| 10 | -5.824 | 0.578 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.23 | 0.561 | air | 10 in the patent, asphere |
| 12 | -34.87 | 0.389 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.577 | 0.727 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -4.8175E-02 | -3.1052E-01 | 5.0226E-01 | -1.1819E-02 | -1.9826E+00 | 2.9275E+00 | -1.3081E+00 |
| 3 | 0 | -1.0439E-01 | -1.4826E-01 | 1.6528E-02 | -1.0968E-01 | 2.8876E-02 | 2.346E-01 | -1.6494E-01 |
| 4 | 19.288 | -2.3928E-02 | 4.3012E-02 | 5.4627E-03 | 3.7155E-02 | -1.5788E-02 | 4.4699E-03 | -1.9079E-02 |
| 5 | 0 | 3.7498E-02 | 1.0927E-01 | -1.0595E-02 | 1.3364E-01 | -3.1734E-02 | -1.7031E-01 | 7.2855E-02 |
| 6 | -7.0356 | -9.2975E-02 | 1.5186E-01 | -1.2555E-01 | -1.7382E-02 | 2.1514E-02 | 6.1952E-02 | -5.1011E-02 |
| 7 | -6.2332 | 2.6308E-02 | -3.406E-03 | -1.7164E-02 | 5.9059E-03 | 0 | 0 | 0 |
| 8 | 0 | -1.1243E-01 | 4.5202E-02 | 3.2986E-02 | -1.5871E-02 | 0 | 0 | 0 |
| 9 | 0 | -1.1588E-01 | 3.5928E-02 | -1.888E-02 | 1.264E-02 | -1.2252E-03 | -1.2784E-04 | 3.259E-04 |
| 10 | -0.023323 | 4.2787E-03 | -1.5898E-02 | 2.7784E-02 | -2.7563E-02 | 1.1133E-02 | -4.3269E-04 | -4.0136E-04 |
| 11 | -3.3236 | -5.8948E-02 | 3.1605E-02 | 1.3204E-02 | -7.677E-03 | 9.0254E-04 | 1.1012E-04 | -4.2294E-05 |
| 12 | 0 | -1.0074E-01 | 3.1657E-02 | -5.0659E-03 | 4.7077E-04 | -3.2969E-06 | -2.3039E-06 | -3.2885E-08 |
| 13 | -7.0102 | -6.5039E-02 | 2.0064E-02 | -4.5673E-03 | 5.4745E-04 | -1.2482E-05 | -4.4025E-06 | 3.4743E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.605 | mm | 0.0144 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.97 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
