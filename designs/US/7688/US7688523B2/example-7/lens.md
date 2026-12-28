# Miniature camera lens, 4 elements, 5.817 mm, f/2.88

- lens: US7688523B2/example-7
- source: US7688523B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.817
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens". It has 4
elements and 8 aspheric surfaces. The focal length is 5.817 mm at f/2.88.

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
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.43 | 0.84 | 1.5318 / 56 | element 1, asphere |
| 3 | -6.047 | 0.05 | air | asphere |
| 4 | 6.279 | 0.4 | 1.583 / 30 | element 2, asphere |
| 5 | 1.802 | 1.63 | air | asphere |
| 6 | 4.781 | 0.92 | 1.583 / 30 | element 3, asphere |
| 7 | 3.087 | 0.47 | air | asphere |
| 8 | 1.824 | 1.14 | 1.5318 / 56 | element 4, asphere |
| 9 | 2.204 | 1 | air | asphere |
| 10 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.403625 | -1.32522E-02 | -2.48146E-03 | -6.85541E-03 | 0 | 0 |
| 3 | -29.6314 | -1.65891E-02 | 1.08492E-03 | -6.18565E-03 | 0 | 0 |
| 4 | -30 | -3.25199E-02 | 3.13563E-02 | -1.03164E-02 | 1.29181E-03 | 0 |
| 5 | 0.48805 | -7.98554E-02 | 3.82313E-02 | -1.64131E-02 | 4.56374E-03 | -2.22199E-03 |
| 6 | -1.57571 | -7.84038E-03 | 1.44951E-03 | -7.68916E-04 | 1.06609E-04 | -4.15E-06 |
| 7 | -22.8808 | 9.61994E-04 | 8.06526E-04 | -5.22517E-04 | 6.9079E-05 | -3.04E-06 |
| 8 | -5.32726 | -1.54789E-02 | 1.17813E-03 | 2.3521E-05 | -4.029E-06 | 1.03E-07 |
| 9 | -4.50315 | -1.58654E-02 | 1.63631E-03 | -2.04459E-04 | 1.563E-05 | -3.68E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.817 | mm | 0.0233 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.25 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Image height 3.564 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
