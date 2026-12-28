# Miniature camera lens, 4 elements, 1.83 mm, f/2.6

- lens: US8760776B2/embodiment-3
- source: US8760776B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.83
- f_number: 2.6
- half_field_deg: 35.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly having four lenses". It has 4 elements and 8 aspheric surfaces. The focal length is 1.83 mm
at f/2.6, with a half field of 35.1 degrees.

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
- Half field: 35.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.078 | air | stop |
| 2 | 0.72463 | 0.343 | 1.544 / 55.9 | element 1, asphere |
| 3 | -100 | 0.066 | air | asphere |
| 4 | -2.56926 | 0.2 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.4346 | 0.174 | air | asphere |
| 6 | -1.61498 | 0.4 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.37054 | 0.03 | air | asphere |
| 8 | -57.9336 | 0.204 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.4288 | 0.3 | air | asphere |
| 10 | infinity | 0.2 | 1.516 / 64.1 |  |
| 11 | infinity | 0.309 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.370606 | 2.19841E-01 | -1.86193E+00 | 2.26117E+01 | -1.21274E+02 | 0 | 0 | 0 |
| 3 | 50 | -3.3878E-01 | -6.06126E+00 | -2.60398E+00 | -4.85774E+01 | 0 | 0 | 0 |
| 4 | -85.5572 | -9.26431E-01 | -3.84226E+00 | -2.84407E+01 | 1.88018E+02 | -3.98092E+02 | 0 | 0 |
| 5 | 45.7407 | 5.99411E-01 | -3.8088E+00 | 9.70473E+00 | 0 | 0 | 0 | 0 |
| 6 | 10.639 | 6.43464E-01 | 1.36802E+00 | 3.25201E+01 | -3.82892E+02 | 1.6981E+03 | -3.50412E+03 | 2.67828E+03 |
| 7 | -4.02058 | -5.89641E-01 | 1.47079E+00 | 1.66711E+01 | -4.574E+01 | -2.93148E+01 | 1.80996E+02 | -1.48883E+02 |
| 8 | 1 | -7.45617E-01 | 2.44634E+00 | -4.27448E+00 | 6.21852E+00 | -7.00715E+00 | 4.72589E+00 | -1.3508E+00 |
| 9 | -8.00044 | -1.02207E+00 | 2.87904E+00 | -6.60847E+00 | 1.01685E+01 | -9.97783E+00 | 5.65782E+00 | -1.37835E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.83 | mm | 0.00732 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.32 | mm | 0.0106 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.29 | mm | 0.0183 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.79 | mm | 0.00632 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.78 | mm | 0.00624 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
