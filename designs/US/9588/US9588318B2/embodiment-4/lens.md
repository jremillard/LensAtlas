# Miniature camera lens, 6 elements, 4.61 mm, f/2.06

- lens: US9588318B2/embodiment-4
- source: US9588318B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.61
- f_number: 2.06
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
system, image capturing device and portable device". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.61 mm at f/2.06, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.419 | air | stop |
| 2 | 1.727 | 0.606 | 1.544 / 55.9 | element 1, asphere |
| 3 | 8.032 | 0.068 | air | asphere |
| 4 | 4.337 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.348 | 0.287 | air | asphere |
| 6 | 7.671 | 0.642 | 1.544 / 55.9 | element 3, asphere |
| 7 | -289.604 | 0.416 | air | asphere |
| 8 | -18.804 | 0.304 | 1.639 / 23.5 | element 4, asphere |
| 9 | 40.78 | 0.178 | air | asphere |
| 10 | 4.453 | 0.494 | 1.639 / 23.5 | element 5, asphere |
| 11 | 4.533 | 0.297 | air | asphere |
| 12 | 2.684 | 0.862 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.871 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.307 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.62785 | -1.1984E-02 | -2.4903E-02 | 7.8701E-02 | -1.3609E-01 | 1.0381E-01 | -3.143E-02 | 0 |
| 3 | -35.65 | -1.4252E-01 | 3.9021E-01 | -6.376E-01 | 6.431E-01 | -3.5624E-01 | 7.9618E-02 | 0 |
| 4 | -29.107 | -2.0799E-01 | 5.458E-01 | -8.8843E-01 | 9.1802E-01 | -5.312E-01 | 1.2834E-01 | 0 |
| 5 | -19.144 | 3.2173E-02 | 1.3613E-01 | -3.5657E-01 | 5.1834E-01 | -3.7722E-01 | 1.1452E-01 | 0 |
| 6 | -1 | -3.9572E-02 | 9.8033E-02 | -3.1038E-01 | 5.6657E-01 | -5.8499E-01 | 3.1634E-01 | -6.7081E-02 |
| 7 | 5 | -1.3291E-02 | -2.0812E-02 | 9.0178E-02 | -2.0033E-01 | 2.1056E-01 | -1.1E-01 | 2.3616E-02 |
| 8 | 1 | -5.5852E-02 | 3.3811E-02 | 5.0639E-04 | -4.5273E-02 | 3.3213E-02 | -9.09E-03 | 0 |
| 9 | -7.8321 | -3.7519E-02 | -3.3422E-02 | 4.645E-02 | -2.7762E-02 | 8.0206E-03 | -9.064E-04 | 0 |
| 10 | -60.163 | 1.1598E-01 | -1.6994E-01 | 9.5228E-02 | -3.2367E-02 | 5.7516E-03 | -3.9307E-04 | 0 |
| 11 | -90 | 7.0629E-02 | -7.9439E-02 | 3.2511E-02 | -7.7746E-03 | 9.8805E-04 | -5.0408E-05 | 0 |
| 12 | -1.492 | -1.9411E-01 | 6.2555E-02 | -1.2703E-02 | 2.0563E-03 | -2.4608E-04 | 1.7567E-05 | -5.3628E-07 |
| 13 | -2.8741 | -1.0861E-01 | 3.6384E-02 | -9.633E-03 | 1.7331E-03 | -1.9112E-04 | 1.156E-05 | -2.9157E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.61 | mm | 0.0184 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.91 | mm | 0.0313 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.42 | mm | 0.0674 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.74 | mm | 0.11 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -20.1 | mm | 0.161 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 116.13 | mm | 0.929 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -18.12 | mm | 0.145 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
