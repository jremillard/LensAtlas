# Miniature camera lens, 4 elements, 3.41 mm, f/2.88

- lens: US8004777B2/example-15
- source: US8004777B2
- example: Example 15, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.41
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup unit and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
3.41 mm at f/2.88.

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
| 2 | 1.346 | 0.577 | 1.5305 / 55.7 | element 1, asphere |
| 3 | 33.174 | 0.05 | air | asphere |
| 4 | 4.831 | 0.35 | 1.632 / 23.4 | element 2, asphere |
| 5 | 1.87 | 0.454 | air | asphere |
| 6 | -4.83 | 0.552 | 1.5305 / 55.7 | element 3, asphere |
| 7 | -1.781 | 0.431 | air | asphere |
| 8 | 2.231 | 0.448 | 1.5305 / 55.7 | element 4, asphere |
| 9 | 1.024 | 0.6 | air | asphere |
| 10 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.28483 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.140576 | 3.11424E-03 | 2.59219E-02 | -1.15754E-02 | 3.96794E-02 | 0 |
| 3 | -29.882 | 3.38572E-02 | 1.58745E-01 | -8.27025E-03 | 6.42671E-02 | 0 |
| 4 | -7.82217 | -6.03188E-03 | 1.72522E-01 | 6.78036E-02 | -9.14885E-02 | 0 |
| 5 | -0.570687 | 3.19669E-02 | 3.49013E-02 | 1.08012E-01 | 4.85856E-02 | 0 |
| 6 | 19.7888 | 9.68469E-02 | -1.3518E-01 | 1.37422E-01 | -6.35003E-02 | 0 |
| 7 | -3.06571 | 3.35323E-02 | -2.61538E-02 | 3.71421E-02 | 1.9409E-02 | -1.93848E-02 |
| 8 | -30 | -2.57584E-01 | 1.34386E-01 | -3.01661E-02 | 3.92204E-03 | -3.38526E-04 |
| 9 | -7.12076 | -1.43701E-01 | 4.92795E-02 | -1.24559E-02 | 1.63256E-03 | -7.23404E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.41 | mm | 0.0136 | printed | TABLE-US-00015 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.29 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Image height 2.24 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
