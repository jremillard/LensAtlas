# Miniature camera lens, 4 elements, 3.37 mm, f/2.06

- lens: US8004777B2/example-9
- source: US8004777B2
- example: Example 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.37
- f_number: 2.06
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup unit and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
3.37 mm at f/2.06.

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
| 2 | 2.294 | 0.88 | 1.5305 / 55.7 | element 1, asphere |
| 3 | -2.63 | 0.05 | air | asphere |
| 4 | 5.205 | 0.35 | 1.632 / 23.4 | element 2, asphere |
| 5 | 1.591 | 0.57 | air | asphere |
| 6 | -3.902 | 0.79 | 1.5305 / 55.7 | element 3, asphere |
| 7 | -1.123 | 0.24 | air | asphere |
| 8 | 2.205 | 0.4 | 1.5305 / 55.7 | element 4, asphere |
| 9 | 0.843 | 0.6 | air | asphere |
| 10 | infinity | 0.145 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.389584 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.426143 | -2.60659E-02 | -5.10879E-02 | 4.20774E-02 | -4.83854E-02 | 0 |
| 3 | -5.50299 | -3.53091E-02 | -3.5218E-02 | 2.86581E-02 | -2.69244E-02 | 0 |
| 4 | -26.7865 | -6.01801E-02 | 5.92285E-02 | -8.36401E-03 | -1.80025E-04 | 0 |
| 5 | -4.25797 | 5.58734E-03 | 4.35007E-02 | -2.49291E-02 | 1.13946E-02 | 0 |
| 6 | 3.13377 | 3.79419E-02 | -1.03506E-01 | 1.24056E-01 | -5.01954E-02 | 0 |
| 7 | -2.04853 | 1.66745E-02 | -4.62444E-02 | 1.91155E-02 | 1.8207E-02 | -6.53722E-03 |
| 8 | -29.9811 | -1.84072E-01 | 9.44057E-02 | -2.75788E-02 | 5.20127E-03 | -4.43099E-04 |
| 9 | -5.06574 | -1.20413E-01 | 5.02273E-02 | -1.59657E-02 | 2.49403E-03 | -1.43545E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.37 | mm | 0.0135 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.39 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Image height 2.24 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
