# Miniature camera lens, 4 elements, 4.7 mm, f/3.26

- lens: US7474478B2/example-6
- source: US7474478B2
- example: Example 6, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: 3.26
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length
is 4.7 mm at f/3.26.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.207 | 0.94 | 1.5318 / 56 | element 1, asphere |
| 2 | -6.312 | 0.1 | air | asphere |
| 3 | -1726.15 | 0.56 | 1.583 / 30 | element 2, asphere |
| 4 | 2.433 | 0.63 | air | asphere |
| 5 | -5.047 | 1.16 | 1.5318 / 56 | element 3, asphere |
| 6 | -1.283 | 0.1 | air | asphere |
| 7 | 4.211 | 0.7 | 1.5318 / 56 | element 4, asphere |
| 8 | 1.16 | 0.55 | air | asphere |
| 9 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 10 | infinity | 0.810381 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.9808 | 1.6301E-02 | 1.66971E-02 | -8.83407E-03 | -3.3911E-03 | 0 |
| 2 | -5.10353 | 2.24977E-02 | 1.28009E-02 | 1.98675E-03 | -5.83842E-03 | 0 |
| 3 | -30 | -8.55284E-03 | 1.70462E-02 | -2.40422E-03 | 6.84641E-05 | 0 |
| 4 | 0.283551 | -1.11127E-02 | -5.42827E-03 | 7.69976E-03 | 1.03839E-04 | -5.08299E-04 |
| 5 | 4.61732 | 5.32065E-02 | -3.03552E-02 | 1.11712E-02 | -7.20855E-04 | -7.03063E-05 |
| 6 | -4.41668 | -5.35561E-02 | 3.23473E-02 | -1.76804E-02 | 7.13447E-03 | -9.50534E-04 |
| 7 | -8.26093 | -8.52604E-02 | 1.78954E-02 | -6.42071E-04 | -1.06989E-04 | 6.36207E-06 |
| 8 | -5.6888 | -5.78043E-02 | 1.21245E-02 | -2.06033E-03 | 1.97055E-04 | -7.36178E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.81 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Image height 2.815 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
