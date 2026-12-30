# Miniature camera lens, 4 elements, 4.4 mm, f/2

- lens: US7907353B2/example-7
- source: US7907353B2
- example: Example 7, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.4
- f_number: 2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Image pickup lens and image pickup
apparatus". It has 4 elements and 8 aspheric surfaces. The focal length is 4.4 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.580 | 0.67 | 1.553 / 71.7 | element 1, asphere |
| 2 | 5.075 | 0.1 | air | asphere |
| 3 | infinity | 0.64 | air | stop |
| 4 | -2.041 | 0.42 | 1.650 / 12.0 | element 2, asphere |
| 5 | -3.017 | 0.3 | air | asphere |
| 6 | -1.640 | 0.75 | 1.523 / 56.0 | element 3, asphere |
| 7 | -1.135 | 0.12 | air | asphere |
| 8 | 2.594 | 0.68 | 1.523 / 56.0 | element 4, asphere |
| 9 | 1.276 | 1.07 | air | asphere |
| 10 | infinity | 0.15 | 1.519 / 64.3 | filter or cover glass |
| 11 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.795 | 3.27E-02 | -1.456E-02 | 3.887E-02 | -3.533E-02 |
| 2 | 0 | -1.854E-02 | 8.557E-03 | -1.061E-01 | 6.017E-02 |
| 4 | 0 | -1.134E-01 | -1.658E-01 | 2.016E-01 | -1.472E-01 |
| 5 | 0.173 | 1.133E-04 | -8.589E-02 | 6.315E-02 | 6.474E-03 |
| 6 | 0 | 2.258E-01 | -1.718E-01 | 7.945E-02 | -8.773E-03 |
| 7 | -3.391 | -2.712E-02 | 1.766E-02 | -9.12E-03 | 2.322E-03 |
| 8 | -2.202 | -7.389E-02 | 1.54E-02 | 0 | 0 |
| 9 | -6.501 | -3.431E-02 | 3.945E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4 | mm | 0.0971 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 5.3 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
