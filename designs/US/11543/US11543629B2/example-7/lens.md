# Wide-angle lens, 5 elements, 0.89 mm, f/2.27

- lens: US11543629B2/example-7
- source: US11543629B2
- example: Example 7, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.89
- f_number: 2.27
- half_field_deg: 64.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system
including five lenses of −+−+− or −+−++ refractive powers". It has 5 elements and 10 aspheric
surfaces. The focal length is 0.89 mm at f/2.27, with a half field of 64.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 700 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 64.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.4476 | 0.2614 | 1.55 / 56.1 | element 1, asphere |
| 2 | 1.1288 | 0.6057 | air | asphere |
| 3 | infinity | -0.0155 | air | stop in the patent, stop |
| 4 | 1.209 | 0.3824 | 1.55 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | -0.8927 | 0.0816 | air | 4 in the patent, asphere |
| 6 | -5.924 | 0.2684 | 1.68 / 19.3 | 5 in the patent, element 3, asphere |
| 7 | 2.287 | 0.0677 | air | 6 in the patent, asphere |
| 8 | 8.3477 | 0.4657 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -1.2732 | 0.0613 | air | 8 in the patent, asphere |
| 10 | 0.6956 | 0.294 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 0.6452 | 0.277 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.1219 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 98.779 | 1.4014E+00 | -3.7904E+00 | 6.3292E+00 | 8.9986E-01 | -2.8086E+01 | 6.0351E+01 | -6.3169E+01 |
| 2 | 3.4131 | 4.1917E+00 | -5.941E+01 | 7.1479E+02 | -4.8704E+03 | 1.8315E+04 | -3.4637E+04 | 2.543E+04 |
| 4 | -7.9126 | 2.68E-01 | -1.7154E+01 | 3.1943E+02 | -2.161E+03 | -7.746E+04 | 1.8533E+06 | -1.7859E+07 |
| 5 | 3.639 | -9.0939E-01 | -9.457E+00 | 2.3286E+02 | -1.9051E+03 | 7.6256E+03 | -1.5421E+04 | 1.2536E+04 |
| 6 | 93.706 | -1.8329E+00 | -2.4981E+01 | 7.5781E+02 | -1.105E+04 | 9.8139E+04 | -5.5105E+05 | 1.8829E+06 |
| 7 | -6.7534 | -7.0485E-01 | -7.8713E+00 | 1.0652E+02 | -5.9625E+02 | 1.8157E+03 | -2.9436E+03 | 1.8054E+03 |
| 8 | 12.3331 | 3.921E-01 | -9.4429E+00 | 7.5901E+01 | -3.141E+02 | 7.251E+02 | -9.3087E+02 | 5.6196E+02 |
| 9 | -0.0687 | -4.1243E+00 | 4.88E+01 | -3.2556E+02 | 1.3607E+03 | -3.5615E+03 | 5.7906E+03 | -5.6378E+03 |
| 10 | -0.804 | -3.9312E+00 | 2.8477E+01 | -1.6536E+02 | 6.0395E+02 | -1.4318E+03 | 2.218E+03 | -2.173E+03 |
| 11 | -2.1544 | -1.4272E-01 | -2.0408E+00 | 6.3678E+00 | -9.8879E+00 | 9.3024E+00 | -5.5139E+00 | 2.0132E+00 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 3.3935E+01 | -7.4797E+00 |
| 2 | 0 | 0 |
| 4 | 8.4845E+07 | -1.6233E+08 |
| 5 | 0 | 0 |
| 6 | -3.5372E+06 | 2.7856E+06 |
| 7 | 1.0663E+03 | -1.5059E+03 |
| 8 | -2.2233E+01 | -9.2887E+01 |
| 9 | 2.9914E+03 | -6.611E+02 |
| 10 | 1.2164E+03 | -2.9423E+02 |
| 11 | -4.1317E-01 | 3.6388E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.89 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.9 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.01 | mm | 0.00808 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.4 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.06 | mm | 0.0165 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10 | mm | 0.08 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 64.3 deg | 1.82 | mm | 0.0364 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, object distance.
- **Doubtful value** `f_element2` (calculated 0.998122): 1.01 vs 0.998, two-decimal index 1.55 is
  rounded.
- **Doubtful value** `f_element5` (calculated 9.91609): 10.00 vs 9.92, rounded index 1.67.
