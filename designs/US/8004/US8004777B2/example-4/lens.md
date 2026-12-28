# Miniature camera lens, 4 elements, 4.32 mm, f/2.88

- lens: US8004777B2/example-4
- source: US8004777B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.32
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup unit and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
4.32 mm at f/2.88.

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
| 2 | 2.478 | 0.62 | 1.5305 / 55.7 | element 1, asphere |
| 3 | -5.648 | 0.05 | air | asphere |
| 4 | 2.196 | 0.35 | 1.632 / 23.4 | element 2, asphere |
| 5 | 1.285 | 0.5 | air | asphere |
| 6 | -3.847 | 0.53 | 1.5305 / 55.7 | element 3, asphere |
| 7 | -2.023 | 1.29 | air | asphere |
| 8 | 2.379 | 0.45 | 1.5305 / 55.7 | element 4, asphere |
| 9 | 1.298 | 0.55 | air | asphere |
| 10 | infinity | 0.145 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.385498 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.519345 | -9.95441E-03 | -3.70079E-02 | 3.18913E-02 | -2.41371E-02 | 0 |
| 3 | -14.982 | -2.50549E-02 | 2.1801E-02 | -1.73279E-02 | -5.35663E-03 | 0 |
| 4 | -7.43881 | -7.1149E-03 | 2.54373E-02 | 8.08177E-03 | -6.87053E-03 | 0 |
| 5 | -2.51309 | 5.60764E-03 | 2.43503E-02 | 1.39954E-02 | -8.39252E-03 | 0 |
| 6 | -0.383212 | 3.71992E-02 | 4.50174E-02 | 3.12756E-02 | -2.43267E-02 | 0 |
| 7 | -1.97948 | 1.13576E-02 | 2.44582E-02 | 2.73189E-02 | 5.77074E-03 | -8.90552E-03 |
| 8 | -22.1858 | -1.07862E-01 | 3.37516E-02 | -5.9066E-03 | 6.70129E-04 | -3.5435E-05 |
| 9 | -6.65018 | -6.78815E-02 | 1.60488E-02 | -3.05089E-03 | 3.11376E-04 | -1.1992E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.32 | mm | 0.0173 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.38 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 2.835 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
