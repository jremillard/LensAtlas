# Miniature camera lens, 5 elements, 2.74 mm, f/2.88

- lens: US8111471B2/table-1
- source: US8111471B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.74
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device,
and portable terminal". It has 5 elements and 6 aspheric surfaces. The focal length is 2.74 mm at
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
| 1 | 0.861 | 0.25 | 1.514 / 58.1 | element 1, asphere |
| 2 | infinity | 0.3 | 1.6492 / 29.9 | stop |
| 3 | infinity | 0.05 | 1.514 / 58.1 | element 2 |
| 4 | 1.821 | 0.493 | air | asphere |
| 5 | -1.314 | 0.465 | 1.5264 / 53.8 | element 3, asphere |
| 6 | -1.344 | 0.406 | air | asphere |
| 7 | 1.542 | 0.083 | 1.514 / 58.1 | element 4, asphere |
| 8 | infinity | 0.3 | 1.474 / 56.4 |  |
| 9 | infinity | 0.127 | 1.514 / 58.1 | element 5 |
| 10 | 0.955 | 0.265 | air | asphere |
| 11 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 12 | infinity | 0.168938 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.4487 | -3.1844E-02 | -6.3134E-03 | -3.6913E-01 | 6.1429E-01 | 0 | 0 |
| 4 | 8.8269 | 9.1256E-02 | 2.5991E-01 | -1.5519E+00 | 9.6274E+00 | 0 | 0 |
| 5 | 1.1098 | -4.8314E-01 | -3.6282E-01 | -4.5625E-02 | 2.5632E+00 | -3.6783E+01 | 9.6597E+01 |
| 6 | 1.3715 | -5.0337E-01 | 8.2425E-01 | -9.1265E-01 | 1.589E-01 | 9.8458E-01 | 6.2717E-01 |
| 7 | -12.236 | -5.4692E-01 | 3.3789E-01 | -6.7237E-03 | -5.0642E-02 | 1.197E-02 | 0 |
| 10 | -5.7937 | -1.9051E-01 | 8.5532E-02 | -4.5603E-02 | 1.6487E-02 | -2.3766E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.74 | mm | 0.011 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 1.75 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, stop.
