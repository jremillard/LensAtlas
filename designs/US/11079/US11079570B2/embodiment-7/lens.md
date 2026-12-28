# Infrared lens, 4 elements, 6.83 mm, f/2.68

- lens: US11079570B2/embodiment-7
- source: US11079570B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 6.83
- f_number: 2.68
- half_field_deg: 12
- wavelength_um: 1.55
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly
and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length is 6.83 mm at
f/2.68, with a half field of 12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 1.55 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15000 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5 | air |  |
| 2 | 1.482 | 0.617 | 1.531 / 55.9 | element 1, asphere |
| 3 | 1.389 | 0.05 | air | asphere |
| 4 | 1.329 | 0.458 | 1.531 / 55.9 | element 2, asphere |
| 5 | 5.268 | 0.267 | air | asphere |
| 6 | infinity | 0.62 | air | stop |
| 7 | -2.853 | 0.199 | 1.627 / 19.4 | element 3, asphere |
| 8 | -21.828 | 0.378 | air | asphere |
| 9 | -2.953 | 0.28 | 1.627 / 19.4 | element 4, asphere |
| 10 | -10.486 | 1 | air | asphere |
| 11 | infinity | 0.21 | 1.501 / 64.2 |  |
| 12 | infinity | 1.32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.1439 | 9.6927E-02 | 3.4765E-02 | -9.1892E-02 | 9.0286E-02 | -4.7417E-02 | 9.0076E-03 | 0 |
| 3 | -2.32 | -1.5839E+00 | 4.1792E+00 | -5.1751E+00 | 3.4068E+00 | -1.1655E+00 | 1.6445E-01 | 0 |
| 4 | -0.96626 | -1.7371E+00 | 4.625E+00 | -5.8391E+00 | 3.8863E+00 | -1.3217E+00 | 1.8123E-01 | 0 |
| 5 | -88.647 | -1.4915E-01 | 7.1833E-01 | -1.2984E+00 | 1.1458E+00 | -5.1522E-01 | 9.3268E-02 | 0 |
| 7 | 6.6577 | 4.0522E-01 | -1.2449E+00 | 4.6567E+00 | -1.867E+01 | 4.2474E+01 | -4.7702E+01 | 2.0841E+01 |
| 8 | 47.217 | 2.9243E-01 | 1.0717E+00 | -9.136E+00 | 2.3195E+01 | -2.7798E+01 | 1.2627E+01 | 7.2893E-02 |
| 9 | -6.1867 | 2.3816E-01 | -4.5978E+00 | 3.0972E+01 | -1.2654E+02 | 2.8562E+02 | -3.3529E+02 | 1.5744E+02 |
| 10 | -57.034 | -1.7365E-01 | 7.2644E-01 | -3.9395E+00 | 9.619E+00 | -1.2684E+01 | 8.5017E+00 | -2.2344E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.83 | mm | 0.0273 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 32.02 | mm | 0.256 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.22 | mm | 0.0258 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.26 | mm | 0.0421 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.66 | mm | 0.0533 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
