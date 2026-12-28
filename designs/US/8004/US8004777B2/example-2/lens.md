# Miniature camera lens, 4 elements, 3.35 mm, f/2.47

- lens: US8004777B2/example-2
- source: US8004777B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.35
- f_number: 2.47
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup unit and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
3.35 mm at f/2.47.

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
| 2 | 2.441 | 0.7 | 1.5305 / 55.7 | element 1, asphere |
| 3 | -2.339 | 0.05 | air | asphere |
| 4 | 3.452 | 0.35 | 1.632 / 23.4 | element 2, asphere |
| 5 | 1.413 | 0.55 | air | asphere |
| 6 | -2.01 | 0.55 | 1.5305 / 55.7 | element 3, asphere |
| 7 | -1.102 | 0.42 | air | asphere |
| 8 | 2.182 | 0.4 | 1.5305 / 55.7 | element 4, asphere |
| 9 | 0.96 | 0.6 | air | asphere |
| 10 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.383286 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -3.66163 | -4.45759E-02 | -9.4574E-02 | 5.92487E-02 | -1.30051E-01 | 0 |
| 3 | -0.468797 | -6.18169E-02 | 1.45143E-03 | -6.49489E-03 | -6.14341E-02 | 0 |
| 4 | -21.8627 | -7.96184E-03 | 7.36841E-02 | -6.76132E-03 | -5.65109E-03 | 0 |
| 5 | -2.33834 | 1.70087E-02 | 4.88623E-02 | -1.26793E-02 | 1.92575E-02 | 0 |
| 6 | 0.697353 | 8.1366E-02 | -6.2811E-02 | 2.02501E-01 | -1.28577E-01 | 0 |
| 7 | -2.14913 | -2.10421E-02 | -1.00754E-03 | 6.42007E-02 | 2.00287E-02 | -2.4851E-02 |
| 8 | -29.8524 | -1.67775E-01 | 9.01956E-02 | -2.80439E-02 | 5.60653E-03 | -5.04E-04 |
| 9 | -6.02174 | -1.19923E-01 | 4.80063E-02 | -1.51867E-02 | 2.34861E-03 | -1.28991E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.35 | mm | 0.0134 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.38 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Image height 2.24 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
