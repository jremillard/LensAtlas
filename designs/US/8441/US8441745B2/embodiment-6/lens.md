# Wide-angle lens, 4 elements, 1.28 mm, f/2.35

- lens: US8441745B2/embodiment-6
- source: US8441745B2
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.28
- f_number: 2.35
- half_field_deg: 45.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Optical lens assembly for image
taking". It has 4 elements and 8 aspheric surfaces. The focal length is 1.28 mm at f/2.35, with a
half field of 45.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.7249 | 0.737 | 1.544 / 55.9 | element 1, asphere |
| 2 | 14.9498 | 0.274 | air | asphere |
| 3 | infinity | 0.066 | air | stop |
| 4 | -0.90238 | 0.396 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.95238 | 0.035 | air | asphere |
| 6 | 1.10503 | 0.853 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.4991 | 0.126 | air | asphere |
| 8 | -0.29606 | 0.25 | 1.633 / 23.4 | element 4, asphere |
| 9 | -0.62653 | 0.4 | air | asphere |
| 10 | infinity | 0.4 | 1.516 / 64.1 |  |
| 11 | infinity | 0.332 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | 3.00257E-01 | -2.43782E-01 | 1.62434E-01 | -4.49697E-02 | 0 | 0 |
| 2 | -90 | 1.01094E+00 | -2.53707E+00 | 5.7995E+00 | -8.05769E+00 | 0 | 0 |
| 4 | 2.55908 | 6.13323E-02 | -4.10802E+00 | 8.62283E+01 | -7.58625E+02 | 2.47314E+02 | 3.19074E-06 |
| 5 | 2.20613 | -1.91489E+00 | 1.42041E+01 | -4.89796E+01 | 6.67499E+01 | 4.92442E-06 | 3.14779E-06 |
| 6 | -33.0955 | 3.62608E-01 | -5.71917E-01 | 8.15897E-01 | -4.32034E-01 | 0 | 0 |
| 7 | -2.88973 | -8.01187E-01 | 1.56821E+00 | -8.25253E-01 | 4.17135E-01 | 0 | 0 |
| 8 | -2.00387 | 5.5614E-01 | -8.7239E-01 | 1.07419E+00 | -6.48163E-01 | 0 | 0 |
| 9 | -3.56455 | 1.08734E+00 | -1.30167E+00 | 7.6898E-01 | -2.16572E-01 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.28 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.51 | mm | 0.0601 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 17.64 | mm | 0.141 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.78 | mm | 0.00624 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.25 | mm | 0.01 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
