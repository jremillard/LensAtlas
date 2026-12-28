# Miniature camera lens, 5 elements, 2.73 mm, f/2.88

- lens: US8111471B2/table-4
- source: US8111471B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.73
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device,
and portable terminal". It has 5 elements and 6 aspheric surfaces. The focal length is 2.73 mm at
f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.863 | 0.227 | 1.514 / 58.1 | element 1, asphere |
| 2 | infinity | 0.3 | 1.474 / 56.4 | stop |
| 3 | infinity | 0.05 | 1.54 / 33 | element 2 |
| 4 | 1.829 | 0.492 | air | asphere |
| 5 | -1.423 | 0.462 | 1.5264 / 53.8 | element 3, asphere |
| 6 | -1.427 | 0.374 | air | asphere |
| 7 | 1.389 | 0.093 | 1.514 / 58.1 | element 4, asphere |
| 8 | infinity | 0.3 | 1.6492 / 29.9 |  |
| 9 | infinity | 0.128 | 1.514 / 58.1 | element 5 |
| 10 | 0.925 | 0.265 | air | asphere |
| 11 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 12 | infinity | 0.212604 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.45502 | -5.4218E-02 | 1.5189E-01 | -1.0462E+00 | 1.4234E+00 | 0 | 0 |
| 4 | 8.8425 | 7.312E-02 | 3.7798E-01 | -1.8936E+00 | 8.4286E+00 | 0 | 0 |
| 5 | 1.2639 | -4.0123E-01 | -4.663E-01 | 1.3767E-02 | 4.0622E+00 | -3.4594E+01 | 7.5112E+01 |
| 6 | 1.6071 | -5.0002E-01 | 7.9076E-01 | -8.2493E-01 | 9.7876E-02 | 7.765E-01 | 5.8826E-01 |
| 7 | -9.2483 | -5.5329E-01 | 3.2538E-01 | -3.0038E-03 | -4.8565E-02 | 1.1385E-02 | 0 |
| 10 | -5.0854 | -2.1838E-01 | 1.091E-01 | -5.3425E-02 | 1.5874E-02 | -1.9058E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.73 | mm | 0.0109 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.21 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 1.75 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, stop.
