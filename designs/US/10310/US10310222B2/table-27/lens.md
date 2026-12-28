# Miniature camera lens, 6 elements, 4 mm, f/1.8

- lens: US10310222B2/table-27
- source: US10310222B2
- example: Table 27, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 1.8
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Apple, Inc. from the patent "Imaging lens system". It has 6 elements and
12 aspheric surfaces. The focal length is 4 mm at f/1.8, with a half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2831 | air |  |
| 2 | infinity | -0.2831 | air | stop |
| 3 | 2.2591 | 0.5465 | 1.545 / 56 | element 1, asphere |
| 4 | 6.7599 | 0.2615 | air | asphere |
| 5 | 2.8241 | 0.254 | 1.661 / 20.4 | element 2, asphere |
| 6 | 1.7008 | 0.2174 | air | asphere |
| 7 | 3.4615 | 0.6832 | 1.545 / 56 | element 3, asphere |
| 8 | -16.3098 | 0.44 | air | asphere |
| 9 | -4.15 | 0.4 | 1.545 / 56 | element 4, asphere |
| 10 | 19.9596 | 0.1 | air | asphere |
| 11 | 1.657 | 0.4859 | 1.545 / 56 | element 5, asphere |
| 12 | 7.9636 | 0.42 | air | asphere |
| 13 | 1.5764 | 0.45 | 1.545 / 56 | element 6, asphere |
| 14 | 0.9813 | 0.3315 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | -0.001452 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 6.33685E-03 | -1.70898E-02 | 4.29366E-02 | -5.22087E-02 | 3.25072E-02 | -8.15026E-03 | 0 |
| 4 | 0 | -3.26081E-02 | 1.44101E-02 | 3.29615E-02 | -6.27815E-02 | 4.20435E-02 | -1.13165E-02 | 0 |
| 5 | 0 | -2.24435E-01 | 1.41673E-01 | -3.30434E-02 | -7.48612E-03 | -2.71107E-02 | 3.17555E-02 | -9.94516E-03 |
| 6 | 0 | -2.46041E-01 | 1.27268E-01 | 1.25015E-02 | -9.40879E-02 | 7.08112E-02 | -2.4398E-02 | 3.33824E-03 |
| 7 | 0 | -2.48488E-02 | -2.53024E-02 | -9.19257E-03 | 4.5514E-02 | -4.9142E-02 | 2.09901E-02 | -3.09498E-03 |
| 8 | 0 | -5.56212E-03 | 1.47432E-02 | -6.8705E-02 | 6.63355E-02 | -3.82396E-02 | 1.14207E-02 | -1.34155E-03 |
| 9 | 0 | -9.56909E-02 | 2.09734E-01 | -3.17043E-01 | 2.81432E-01 | -1.49588E-01 | 4.84136E-02 | -8.75272E-03 |
| 10 | 0 | -3.38929E-01 | 2.57576E-01 | -1.55825E-01 | 6.79933E-02 | -1.8315E-02 | 5.36156E-03 | -1.7375E-03 |
| 11 | -1 | -3.16836E-02 | -4.54441E-02 | 4.87886E-02 | -8.42348E-02 | 7.24781E-02 | -3.16231E-02 | 7.23469E-03 |
| 12 | 0 | 2.42384E-01 | -1.42736E-01 | -5.76241E-02 | 1.02321E-01 | -5.60202E-02 | 1.68682E-02 | -2.9802E-03 |
| 13 | -1 | -3.36221E-01 | 1.00269E-01 | 5.05812E-02 | -7.15132E-02 | 3.56805E-02 | -9.64108E-03 | 1.47848E-03 |
| 14 | -1 | -4.49994E-01 | 2.9939E-01 | -1.59025E-01 | 6.09757E-02 | -1.62042E-02 | 2.88416E-03 | -3.25516E-04 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 6.47538E-04 | 0 |
| 10 | 2.43343E-04 | 0 |
| 11 | -8.20878E-04 | 3.61682E-05 |
| 12 | 2.89838E-04 | -1.19745E-05 |
| 13 | -1.20721E-04 | 4.06915E-06 |
| 14 | 2.0933E-05 | -5.81931E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
