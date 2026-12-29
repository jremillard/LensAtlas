# Miniature camera lens, 4 elements, 2.98 mm

- lens: US8988794B2/example-2
- source: US8988794B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.98
- f_number: 2.41
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 4 elements and 8 aspheric surfaces. The focal length
is 2.98 mm, with a half field of 38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.08 | air | stop |
| 2 | 2.06 | 0.72 | 1.53048 / 55.71 | element 1, asphere |
| 3 | -5.059 | 0.07 | air | asphere |
| 4 | -81.306 | 0.29 | 1.63415 / 23.96 | element 2, asphere |
| 5 | 3.733 | 0.41 | air | asphere |
| 6 | -3.376 | 0.73 | 1.53048 / 55.71 | element 3, asphere |
| 7 | -0.792 | 0.16 | air | asphere |
| 8 | 22.199 | 0.54 | 1.53048 / 55.71 | element 4, asphere |
| 9 | 0.922 | 0.73 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.502 | -4.92101E-02 | 1.04726E-01 | -7.28218E-01 | 1.51279E+00 | -1.41668E+00 | 0 |
| 3 | -6.822 | -3.83845E-01 | 4.038E-01 | 1.23798E-01 | -8.19376E-01 | 3.99327E-01 | 0 |
| 4 | 600.283 | -3.66039E-01 | 3.08151E-01 | 4.65487E-01 | -8.25242E-01 | 3.51559E-01 | 0 |
| 5 | -8.086 | -1.01925E-03 | -1.09544E-01 | 3.47752E-01 | -3.43013E-01 | 1.41171E-01 | 0 |
| 6 | -2.479 | 1.3807E-02 | 8.36183E-02 | -2.77508E-01 | 2.69411E-01 | -1.27419E-01 | 0 |
| 7 | -3.164 | -1.47836E-01 | 2.01287E-01 | -2.55E-01 | 1.64134E-01 | -3.80057E-02 | 0 |
| 8 | -95.838 | -1.63747E-02 | -7.64721E-02 | 4.51689E-02 | -9.60983E-03 | 7.35634E-04 | 9.73765E-07 |
| 9 | -5.412 | -6.1202E-02 | 1.71576E-02 | -4.66505E-03 | 5.34481E-04 | -3.9534E-05 | 2.56067E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.98 | mm | 0.0119 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- Aperture: the plots of the patent are labelled with this F-number.
