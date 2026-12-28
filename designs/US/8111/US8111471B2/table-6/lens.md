# Miniature camera lens, 4 elements, 2.75 mm, f/2.88

- lens: US8111471B2/table-6
- source: US8111471B2
- example: Table 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.75
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device,
and portable terminal". It has 4 elements and 6 aspheric surfaces. The focal length is 2.75 mm at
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
| 1 | 0.877 | 0.242 | 1.514 / 58.1 | element 1, asphere |
| 2 | infinity | 0.3 | 1.6492 / 29.9 | stop |
| 3 | infinity | 0.05 | 1.514 / 58.1 | element 2 |
| 4 | 1.924 | 0.506 | air | asphere |
| 5 | -1.512 | 0.538 | 1.5264 / 53.8 | element 3, asphere |
| 6 | -1.323 | 0.499 | air | asphere |
| 7 | 1.505 | 0.4 | 1.632 / 23.4 | element 4, asphere |
| 8 | 0.823 | 0.265 | air | asphere |
| 9 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 10 | infinity | 0.111197 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.7516 | -6.9312E-02 | -3.0162E-01 | 5.7902E-01 | -2.5287E+00 | 0 | 0 |
| 4 | 10.091 | 8.1654E-02 | 3.0135E-01 | -1.5402E+00 | 7.7679E+00 | 0 | 0 |
| 5 | -0.46562 | -4.8486E-01 | -5.1244E-01 | 4.5175E-02 | 6.0681E+00 | -3.7256E+01 | 7.2437E+01 |
| 6 | 0.74923 | -4.2849E-01 | 7.2937E-01 | -1.0055E+00 | 3.3094E-01 | 1.1197E+00 | -3.2574E-01 |
| 7 | -16.759 | -6.2532E-01 | 3.6215E-01 | 3.3901E-04 | -5.4081E-02 | 1.2256E-02 | 0 |
| 8 | -7.0066 | -2.5128E-01 | 1.2397E-01 | -5.6186E-02 | 1.7834E-02 | -2.4093E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.75 | mm | 0.011 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Image height 1.75 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, stop.
