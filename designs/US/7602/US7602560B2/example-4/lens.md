# Miniature camera lens, 3 elements, 2.84 mm, f/2.88

- lens: US7602560B2/example-4
- source: US7602560B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.84
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 3 elements and 6 aspheric surfaces. The focal length
is 2.84 mm at f/2.88.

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
| 1 | infinity | -0.13 | air | stop in the patent, stop |
| 2 | 0.881 | 0.59 | 1.5318 / 56 | 1 in the patent, element 1, asphere |
| 3 | 1.492 | 0.36 | air | 2 in the patent, asphere |
| 4 | 7.302 | 0.5 | 1.583 / 30 | 3 in the patent, element 2, asphere |
| 5 | 1.68 | 0.2 | air | 4 in the patent, asphere |
| 6 | 1.189 | 0.81 | 1.5318 / 56 | 5 in the patent, element 3, asphere |
| 7 | 2.207 | 0.3 | air | 6 in the patent, asphere |
| 8 | infinity | 0.4 | 1.51633 / 64.1 | 7 in the patent |
| 9 | infinity | 0.195994 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.8179 | 3.3484E-01 | 6.4428E-01 | -4.3931E+00 | 1.9161E+01 | -2.8148E+01 |
| 3 | 1.0945 | 1.5009E-01 | 1.1935E+00 | -6.9791E+00 | 3.7606E+01 | -5.026E+01 |
| 4 | 25.634 | -4.2945E-01 | 1.0353E+00 | -3.1071E+00 | 3.9021E+00 | -1.2854E+00 |
| 5 | -30.011 | -3.0045E-01 | 5.8608E-01 | -8.5778E-01 | 6.4385E-01 | -1.9768E-01 |
| 6 | -9.3281 | -2.2896E-01 | 1.3145E-01 | -4.5937E-02 | -1.2399E-02 | 5.5338E-03 |
| 7 | -13.727 | -8.4177E-02 | -2.12E-02 | 1.2202E-02 | -9.744E-04 | -9.6373E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.84 | mm | 0.0114 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.2 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Image height 1.75 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, number of surfaces.
