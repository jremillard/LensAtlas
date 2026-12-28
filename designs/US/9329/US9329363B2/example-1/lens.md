# Miniature camera lens, 5 elements, 3.822 mm, f/2.3

- lens: US9329363B2/example-1
- source: US9329363B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.822
- f_number: 2.3
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.822 mm at f/2.3, with a half field of 38.8 degrees.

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
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.051 | air | stop |
| 2 | 2.07496 | 0.772 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -3.12768 | 0.1 | air | asphere |
| 4 | -9.10366 | 0.25 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 3.95091 | 0.577 | air | asphere |
| 6 | -1.9789 | 0.65 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -0.95344 | 0.1 | air | asphere |
| 8 | -6.61197 | 0.409 | 1.63351 / 23.63 | element 4, asphere |
| 9 | -8.42063 | 0.151 | air | asphere |
| 10 | 11.64427 | 0.385 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.19711 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.603 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|
| 2 | -9.8570285 | -1.8912158E-02 | 7.9486439E-01 | -2.5741514E+00 | 3.7518265E+00 | -2.7810905E+00 | 7.3051828E-01 |
| 3 | 6.842442 | -4.691385E-02 | 2.1333975E-01 | -1.4924172E+00 | 2.9075031E+00 | -2.3974118E+00 | 7.316548E-01 |
| 4 | 19.000009 | 6.7432025E-02 | 2.5795604E-02 | -1.1289536E+00 | 2.0733625E+00 | -1.2803948E+00 | 2.8126588E-01 |
| 5 | -21.000009 | 2.1209207E-01 | -3.2760311E-01 | 4.7266878E-01 | -6.8444381E-01 | 6.3393177E-01 | -1.89152E-01 |
| 6 | -2.9384981 | -3.3975307E-02 | 7.0409153E-03 | 2.3984159E-01 | -3.0937989E-01 | 1.6929655E-01 | -4.1262852E-02 |
| 7 | -3.8291138 | -2.0486853E-01 | 2.0677879E-01 | 4.5116248E-02 | -2.4029155E-01 | 2.7222316E-01 | -9.8176677E-02 |
| 8 | -20.997759 | 1.702736E-01 | -3.4600387E-01 | 4.3761298E-01 | -3.6166776E-01 | 1.5895498E-01 | -2.7459149E-02 |
| 9 | 8.6128898 | 2.4398183E-02 | -1.7480496E-01 | 3.5953319E-01 | -3.2219248E-01 | 1.3114946E-01 | -1.9825331E-02 |
| 10 | 16.676169 | -1.7291785E-01 | -1.0878821E-01 | 3.9805247E-01 | -3.0786152E-01 | 1.0296157E-01 | -1.3046393E-02 |
| 11 | -5.2181001 | -2.3965057E-01 | 2.5368034E-01 | -1.2148981E-01 | 2.9013832E-02 | -2.7834228E-03 | -5.8717234E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.822 | mm | 0.0153 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.242 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, radii,
  thicknesses, stop.
