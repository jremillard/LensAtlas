# Miniature camera lens, 4 elements, 3.37 mm, f/2.47

- lens: US8004777B2/example-10
- source: US8004777B2
- example: Example 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.37
- f_number: 2.47
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup unit and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
3.37 mm at f/2.47.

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
| 2 | 2.245 | 0.67 | 1.5305 / 55.7 | element 1, asphere |
| 3 | -2.235 | 0.05 | air | asphere |
| 4 | 3.759 | 0.3 | 1.632 / 23.4 | element 2, asphere |
| 5 | 1.363 | 0.664 | air | asphere |
| 6 | -2.458 | 0.632 | 1.5305 / 55.7 | element 3, asphere |
| 7 | -0.994 | 0.148 | air | asphere |
| 8 | 2.432 | 0.429 | 1.5305 / 55.7 | element 4, asphere |
| 9 | 0.846 | 0.6 | air | asphere |
| 10 | infinity | 0.145 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.493119 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -3.04055 | -5.08259E-02 | -9.12282E-02 | 1.78359E-02 | -1.35118E-01 | 0 |
| 3 | -2.57676 | -5.57768E-02 | -6.21506E-02 | 8.23211E-03 | -5.85198E-02 | 0 |
| 4 | -2.3271 | -4.71611E-02 | 7.94509E-02 | 6.5953E-03 | -1.61603E-03 | 0 |
| 5 | -2.85598 | 3.15459E-02 | 5.35909E-02 | -2.1307E-02 | 3.00176E-02 | 0 |
| 6 | 4.54281 | 1.59892E-01 | -1.3342E-01 | 1.08199E-01 | -2.72226E-02 | 0 |
| 7 | -2.81298 | 2.10335E-02 | -3.60641E-02 | 2.03228E-02 | 1.40642E-02 | -9.30634E-03 |
| 8 | -30 | -1.88138E-01 | 9.71991E-02 | -2.72593E-02 | 5.12675E-03 | -4.78194E-04 |
| 9 | -5.89123 | -1.49216E-01 | 5.66733E-02 | -1.63489E-02 | 2.35813E-03 | -1.17743E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.37 | mm | 0.0135 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.49 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Image height 2.24 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
