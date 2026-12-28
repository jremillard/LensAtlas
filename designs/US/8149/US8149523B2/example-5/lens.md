# Miniature camera lens, 4 elements, 3.92 mm, f/2.88

- lens: US8149523B2/example-5
- source: US8149523B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.92
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length
is 3.92 mm at f/2.88.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.884 | 0.571 | 1.5342 / 54.4 | element 1, asphere |
| 3 | -6201.2 | 0.05 | air | asphere |
| 4 | 2.448 | 0.35 | 1.9227 / 18.9 | element 2, asphere |
| 5 | 1.543 | 0.7 | air | asphere |
| 6 | -22.525 | 1.042 | 1.5305 / 55.7 | element 3, asphere |
| 7 | -1.901 | 0.556 | air | asphere |
| 8 | 1.852 | 0.446 | 1.5305 / 55.7 | element 4, asphere |
| 9 | 0.943 | 0.55 | air | asphere |
| 10 | infinity | 0.145 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.442761 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.25715 | 8.0702E-03 | -1.069E-02 | 4.1641E-02 | -3.1403E-02 | 0 |
| 3 | 15 | 1.2093E-02 | 6.9916E-02 | -3.9289E-02 | 2.897E-02 | -2.1737E-02 |
| 4 | -4.2222 | -1.7581E-02 | 2.3599E-02 | 2.3478E-02 | -2.3496E-02 | 0 |
| 5 | -1.8064 | -8.0067E-03 | 2.0425E-02 | -3.2009E-04 | 3.2502E-02 | -2.5815E-02 |
| 6 | 15 | -6.5225E-03 | 3.0881E-02 | -2.4496E-02 | 1.1007E-02 | -1.8578E-03 |
| 7 | -0.47382 | -2.6558E-03 | 2.0616E-02 | -2.465E-03 | 1.5783E-03 | -3.8403E-04 |
| 8 | -19.665 | -1.4241E-01 | 4.6701E-02 | -6.2757E-03 | 3.8048E-04 | -7.5131E-06 |
| 9 | -5.4601 | -6.1029E-02 | 1.476E-02 | -2.8171E-03 | 3.2434E-04 | -1.437E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.92 | mm | 0.0157 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.44 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 2.835 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
