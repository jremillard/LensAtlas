# Wide-angle lens, 4 elements, 2.49 mm, f/2.38

- lens: US9784945B1/embodiment-4
- source: US9784945B1
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.49
- f_number: 2.38
- half_field_deg: 57
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 2.49 mm at f/2.38, with a half field of 57 degrees.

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
- Half field: 57.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.037 | 0.825 | 1.544 / 56 | element 1, asphere |
| 2 | 4.454 | 1.418 | air | asphere |
| 3 | infinity | 0.119 | air | stop |
| 4 | 3.821 | 1.435 | 1.544 / 56 | element 2, asphere |
| 5 | -0.94 | 0.1 | air | asphere |
| 6 | -1.415 | 0.42 | 1.66 / 20.4 | element 3, asphere |
| 7 | -10.855 | 0.161 | air | asphere |
| 8 | 1.447 | 0.466 | 1.544 / 56 | element 4, asphere |
| 9 | 1.816 | 0.513 | air | asphere |
| 10 | infinity | 0.7 | 1.517 / 64.2 |  |
| 11 | infinity | 0.913 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -90 | 7.437E-02 | -1.7438E-02 | 1.001E-03 | 1.5968E-03 | -5.4823E-04 | 4.9435E-05 |
| 2 | -100 | 2.4191E-01 | -8.2712E-02 | -4.2087E-02 | 1.2039E-01 | -7.4689E-02 | 1.424E-02 |
| 4 | -21.931 | -6.5459E-03 | 1.443E-03 | -3.3353E-01 | 7.5674E-01 | -1.2918E+00 | 9.4339E-01 |
| 5 | -0.74292 | 6.7713E-01 | -1.5352E+00 | 1.6911E+00 | -9.8303E-01 | 2.4648E-01 | -1.1139E-02 |
| 6 | -0.34185 | 9.7224E-01 | -2.055E+00 | 2.3818E+00 | -1.7453E+00 | 7.3731E-01 | -1.2978E-01 |
| 7 | -100 | 2.632E-01 | -4.144E-01 | 3.0497E-01 | -1.316E-01 | 3.2562E-02 | -3.4717E-03 |
| 8 | -0.77398 | -1.2652E-01 | 3.0823E-02 | -9.6254E-03 | 2.7422E-03 | -3.8313E-04 | 1.5584E-05 |
| 9 | -0.72408 | -5.3179E-02 | -2.6914E-02 | 2.0126E-02 | -7.0692E-03 | 1.3234E-03 | -1.0096E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.49 | mm | 0.00996 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.39 | mm | 0.0751 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.55 | mm | 0.0124 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.51 | mm | 0.0201 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.06 | mm | 0.0725 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
