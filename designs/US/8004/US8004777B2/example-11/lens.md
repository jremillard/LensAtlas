# Miniature camera lens, 4 elements, 4.92 mm, f/2.88

- lens: US8004777B2/example-11
- source: US8004777B2
- example: Example 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.92
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup unit and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
4.92 mm at f/2.88.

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
| 1 | infinity | 0.05 | air | stop |
| 2 | 2.16 | 0.761 | 1.5305 / 55.7 | element 1, asphere |
| 3 | -3.667 | 0.05 | air | asphere |
| 4 | -17.871 | 0.45 | 1.5834 / 30 | element 2, asphere |
| 5 | 2.138 | 0.966 | air | asphere |
| 6 | -6.743 | 1.033 | 1.5305 / 55.7 | element 3, asphere |
| 7 | -1.197 | 0.314 | air | asphere |
| 8 | 13.472 | 0.45 | 1.5305 / 55.7 | element 4, asphere |
| 9 | 1.227 | 1.119 | air | asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.502855 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.11954 | -1.11625E-03 | 5.02299E-03 | -2.65336E-02 | 0 | 0 |
| 3 | -3.03775 | 2.13455E-03 | -3.02837E-02 | -4.10446E-03 | 0 | 0 |
| 4 | 30 | -2.37404E-02 | 9.0068E-05 | 7.6489E-03 | 3.48435E-03 | 0 |
| 5 | -0.697034 | -2.64108E-02 | 2.86265E-02 | -1.37433E-03 | 0 | 0 |
| 6 | 2.91724 | 1.79637E-03 | 1.14553E-03 | -2.28329E-03 | 0 | 0 |
| 7 | -4.23647 | -4.75761E-02 | 1.75039E-02 | -1.93795E-03 | -1.10696E-04 | -6.0402E-05 |
| 8 | -15.3274 | -6.48729E-02 | 1.73748E-02 | -1.11303E-03 | -2.29777E-04 | 2.7575E-05 |
| 9 | -6.67032 | -4.74896E-02 | 9.73065E-03 | -1.19692E-03 | 6.5593E-05 | -1.341E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.92 | mm | 0.0197 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Image height 3.24 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
