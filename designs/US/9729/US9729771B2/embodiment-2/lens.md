# Miniature camera lens, 3 elements, 2.444 mm, f/2.3445

- lens: US9729771B2/embodiment-2
- source: US9729771B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.444
- f_number: 2.3445
- half_field_deg: 35.59
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 2.444 mm at
f/2.34, with a half field of 35.59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.5926 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.89924675 | 0.484 | 1.535 / 56.07 | element 1, asphere |
| 2 | 2.585477666 | 0.092 | air | asphere |
| 3 | infinity | 0.352 | air | stop |
| 4 | -1.306912418 | 0.35 | 1.636 / 23.89 | element 2, asphere |
| 5 | -1.974163721 | 0.248 | air | asphere |
| 6 | 1.031227636 | 0.505 | 1.535 / 56.07 | element 3, asphere |
| 7 | 0.988319997 | 0.116 | air | asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 9 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.421557 | -1.00375E-01 | 3.05782E-01 | -1.4751E+00 | -7.63415E-01 | 1.64877E+01 | -3.94093E+01 | 2.52419E+01 |
| 2 | 11.7788 | -1.32434E-01 | 3.0903E+00 | -5.75916E+01 | 5.63846E+02 | -2.99356E+03 | 7.96284E+03 | -8.26865E+03 |
| 4 | -0.0847497 | -6.4665E-01 | -3.03937E+00 | 4.99637E+01 | -3.82239E+02 | 1.49546E+03 | -2.7478E+03 | 1.44313E+03 |
| 5 | -3.75159 | -1.65578E+00 | 5.8873E+00 | -1.68301E+01 | 2.75295E+01 | -6.55406E+00 | -2.71039E+01 | 1.87183E+01 |
| 6 | -12.2013 | -8.26318E-01 | 5.09889E-01 | 3.05388E-01 | -3.18573E-01 | -9.9716E-02 | 1.72775E-01 | -4.67886E-02 |
| 7 | -5.46535 | -4.71291E-01 | 4.21003E-01 | -3.14347E-01 | 1.42937E-01 | -2.6997E-02 | -3.80345E-03 | 1.82731E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4443 | mm | 0.00978 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.337 | mm | 0.0187 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.596 | mm | 0.0608 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.251 | mm | 0.114 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  refractive indices, Abbe numbers.
