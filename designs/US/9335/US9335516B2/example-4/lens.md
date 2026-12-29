# Miniature camera lens, 5 elements, 3.982 mm

- lens: US9335516B2/example-4
- source: US9335516B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.982
- f_number: 2.45
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device
provided with the same". It has 5 elements and 10 aspheric surfaces. The focal length is 3.982 mm.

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
- Half field: 36.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.18819 | 0.523 | 1.544 / 55.9 | element 1, asphere |
| 2 | 13.89063 | 0.031 | air | asphere |
| 3 | infinity | 0.059 | air | stop |
| 4 | -12.50141 | 0.25 | 1.632 / 23.4 | element 2, asphere |
| 5 | 4.00394 | 0.325 | air | asphere |
| 6 | -2.93085 | 0.3 | 1.632 / 23.4 | element 3, asphere |
| 7 | -2.76041 | 0.58 | air | asphere |
| 8 | -1.91282 | 0.34 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.30162 | 0.25 | air | asphere |
| 10 | 13.89063 | 0.597 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.54878 | 0.3 | air | asphere |
| 12 | infinity | 0.25 | 1.517 / 64.2 |  |
| 13 | infinity | 0.502 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -3.8016071 | 2.8123464E-01 | -1.3583831E-01 | 3.6639433E-01 | -7.6705331E-01 | 1.0000079E+00 | -4.948632E-01 |
| 2 | -21 | 3.0173843E-02 | -7.4814153E-02 | 2.5316096E-01 | -4.2885223E-01 | 2.3677245E-01 | 1.4791254E-02 |
| 4 | 9.000009 | 8.8527938E-02 | -1.2755177E-01 | 5.6293159E-01 | -1.6544743E+00 | 2.4393387E+00 | -1.2995851E+00 |
| 5 | 8.99999 | 3.9010611E-02 | 5.2313102E-01 | -2.2333088E+00 | 6.0912109E+00 | -9.2550734E+00 | 6.8523991E+00 |
| 6 | 8.7403068 | -1.087011E-01 | -1.6513291E-01 | 2.3221987E-01 | -6.9392395E-02 | -7.0517155E-01 | 9.306479E-01 |
| 7 | 6.6758054 | -3.0962616E-02 | -9.9395291E-02 | 3.1291427E-01 | -4.2118865E-01 | 3.9668167E-01 | 1.6035839E-03 |
| 8 | 0.8303428 | 3.9554427E-02 | 3.605407E-01 | -7.7818446E-01 | 6.1259072E-01 | -2.1651654E-01 | 3.179926E-02 |
| 9 | -7.8475285 | -2.0224009E-01 | 5.5277708E-01 | -7.145742E-01 | 4.4019942E-01 | -1.292025E-01 | 1.4585562E-02 |
| 10 | -21 | -1.004043E-01 | 3.5891893E-03 | 1.8320707E-02 | -6.6792074E-03 | 9.6517485E-04 | -5.1929589E-05 |
| 11 | -8.7343857 | -7.4387761E-02 | 1.7812663E-02 | -4.9262258E-03 | 9.9352118E-04 | -1.2447077E-04 | 7.2836769E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.982 | mm | 0.0159 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.967 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
