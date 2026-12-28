# Miniature camera lens, 4 elements, 4.22 mm, f/2.88

- lens: US8004777B2/example-14
- source: US8004777B2
- example: Example 14, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.22
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup unit and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
4.22 mm at f/2.88.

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
| 2 | 1.721 | 0.716 | 1.5305 / 55.7 | element 1, asphere |
| 3 | 112.701 | 0.05 | air | asphere |
| 4 | 4.093 | 0.35 | 1.632 / 23.4 | element 2, asphere |
| 5 | 1.784 | 0.635 | air | asphere |
| 6 | -6.829 | 0.68 | 1.5305 / 55.7 | element 3, asphere |
| 7 | -2.113 | 0.912 | air | asphere |
| 8 | 1.966 | 0.45 | 1.5305 / 55.7 | element 4, asphere |
| 9 | 1.029 | 0.55 | air | asphere |
| 10 | infinity | 0.145 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.358382 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.557287 | -3.87529E-03 | 2.76089E-03 | 9.80518E-03 | -6.68125E-03 | 0 |
| 3 | -29.9419 | 5.99754E-02 | 5.19168E-02 | -2.02221E-02 | 2.52517E-02 | 0 |
| 4 | -3.34278 | -1.11534E-02 | 3.63835E-02 | 1.10419E-02 | -9.23944E-03 | 0 |
| 5 | -1.76835 | -1.87127E-03 | 8.51496E-03 | 2.47023E-02 | -5.83535E-03 | 0 |
| 6 | 23.4611 | 5.74265E-03 | 6.78494E-03 | 1.3395E-02 | -1.26263E-02 | 3.82786E-03 |
| 7 | 0.116809 | 2.10331E-03 | 1.44314E-02 | 5.71873E-03 | 1.12536E-03 | -1.03548E-03 |
| 8 | -23.5706 | -1.46672E-01 | 4.75667E-02 | -6.43218E-03 | 3.99116E-04 | -9.0111E-06 |
| 9 | -6.83341 | -6.85342E-02 | 1.66888E-02 | -3.19195E-03 | 3.80593E-04 | -1.85925E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.0169 | printed | TABLE-US-00014 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.36 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Image height 2.835 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
