# Miniature camera lens, 5 elements, 2.44 mm, f/2.88

- lens: US8111471B2/table-2
- source: US8111471B2
- example: Table 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.44
- f_number: 2.88
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device,
and portable terminal". It has 5 elements and 6 aspheric surfaces. The focal length is 2.44 mm at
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
- Field: image heights up to 1.75.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.894 | 0.211 | 1.514 / 58.1 | element 1, asphere |
| 2 | infinity | 0.3 | 1.6492 / 29.9 | stop |
| 3 | infinity | 0.05 | 1.514 / 58.1 | element 2 |
| 4 | 2.024 | 0.44 | air | asphere |
| 5 | -1.321 | 0.551 | 1.5264 / 53.8 | element 3, asphere |
| 6 | -1.437 | 0.262 | air | asphere |
| 7 | 1.011 | 0.193 | 1.514 / 58.1 | element 4, asphere |
| 8 | infinity | 0.3 | 1.474 / 56.4 |  |
| 9 | infinity | 0.052 | 1.514 / 58.1 | element 5 |
| 10 | 0.807 | 0.365 | air | asphere |
| 11 | infinity | 0.2 | 1.5163 / 64.1 |  |
| 12 | infinity | 0.198144 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.45017 | -3.0147E-02 | -4.1257E-01 | 2.0135E+00 | -3.0301E+00 | 0 | 0 |
| 4 | 7.5842 | 1.6963E-02 | 8.3981E-01 | 2.2278E-01 | 8.0664E+00 | 0 | 0 |
| 5 | 0.87857 | -3.0782E-01 | -9.4141E-01 | 8.1061E+00 | 3.7374E+00 | -3.3952E+01 | 9.5374E+01 |
| 6 | 1.6116 | -7.14E-01 | 1.197E+00 | -1.1439E+00 | -2.4877E-01 | 8.9988E-01 | 1.0351E+00 |
| 7 | -6.2062 | -5.5124E-01 | 3.3117E-01 | -4.6084E-03 | -5.0008E-02 | 1.1666E-02 | 0 |
| 10 | -4.0471 | -2.1565E-01 | 1.1138E-01 | -5.3388E-02 | 1.6442E-02 | -2.1473E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.44 | mm | 0.00976 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, stop.
- Field: half of the image diagonal that the text prints.
- Edge of the field: with the printed numbers no ray through the center of the stop gets there.
  Rays that enter at more than 39.7 degrees miss surface 5, and the largest image height reached
  is 1.54 mm. A8 of surface 5 (0.81061E+01) may be ten times too large: with 0.81061E+00 the image
  is sharp to about 29 degrees. The numbers were compared with the text and stay as printed.
