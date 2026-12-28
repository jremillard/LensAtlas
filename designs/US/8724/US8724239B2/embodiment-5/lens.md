# Wide-angle lens, 3 elements, 0.96 mm, f/2.6

- lens: US8724239B2/embodiment-5
- source: US8724239B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.96
- f_number: 2.6
- half_field_deg: 45.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd from the patent "Optical lens system for image
taking". It has 3 elements and 6 aspheric surfaces. The focal length is 0.96 mm at f/2.6, with a
half field of 45.5 degrees.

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
- Half field: 45.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.5267 | 0.492 | 1.65 / 21.4 | element 1, asphere |
| 2 | 6.4947 | 0.436 | air | asphere |
| 3 | infinity | 0.055 | air | stop |
| 4 | 1.15091 | 0.809 | 1.535 / 56.3 | element 2, asphere |
| 5 | -0.38786 | 0.05 | air | asphere |
| 6 | -30.851 | 0.266 | 1.65 / 21.4 | element 3, asphere |
| 7 | 0.68051 | 0.3 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.189 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 8.71569E-01 | -1.10666E+00 | 8.49603E-01 | 6.2597E-01 | -1.52167E+00 | 8.42381E-01 | 0 |
| 2 | 0 | 1.84386E+00 | -1.38509E+00 | -2.63079E+00 | 2.27614E+01 | 2.74281E+01 | 0 | 0 |
| 4 | 2.28298 | -8.52777E-01 | 1.09634E+01 | -1.44811E+02 | 8.99244E+02 | -2.23273E+03 | 0 | 0 |
| 5 | -1.1734 | 5.69435E-01 | -3.57295E+00 | 2.61633E+00 | 2.90353E+01 | -2.06191E+01 | -1.46143E+02 | 0 |
| 6 | -1 | -2.84454E+00 | 4.50268E+00 | -2.85015E+01 | 3.25047E+01 | -7.55341E+01 | 1.68196E+02 | 4.21084E+02 |
| 7 | -2.03021 | -3.27004E+00 | 1.17121E+01 | -3.33613E+01 | 5.49134E+01 | -4.41293E+01 | 4.29278E+00 | 1.15323E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.96 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.52 | mm | 0.0362 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.66 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.02 | mm | 0.00816 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
