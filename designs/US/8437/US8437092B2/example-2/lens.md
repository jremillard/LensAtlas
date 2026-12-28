# Miniature camera lens, 5 elements, 3.92 mm, f/2

- lens: US8437092B2/example-2
- source: US8437092B2
- example: Example 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.92
- f_number: 2
- half_field_deg: 30.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Optical unit and image pickup
apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 3.92 mm at f/2, with a
half field of 30.4 degrees.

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
- Half field: 30.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.683 | 0.465 | 1.531 / 56 | element 1, asphere |
| 2 | 6.069 | 0.26 | air | stop, asphere |
| 3 | 4.307 | 0.746 | 1.531 / 56 | element 2, asphere |
| 4 | -2.951 | 0.05 | air | asphere |
| 5 | 5.465 | 0.613 | 1.632 / 23 | element 3, asphere |
| 6 | 1.808 | 0.499 | air | asphere |
| 7 | 74.074 | 1.117 | 1.531 / 56 | element 4, asphere |
| 8 | -1.08 | 0.45 | air | asphere |
| 9 | -0.873 | 0.5 | 1.531 / 56 | element 5, asphere |
| 10 | -1100 | 0.1 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 |  |
| 12 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.455 | -2.43E-02 | -9.73E-03 | 1.04E-02 | -3.36E-03 |
| 2 | -10 | -3.1E-02 | -1.07E-02 | 2.83E-02 | -1.29E-02 |
| 3 | 3.473 | -3.44E-02 | -3.29E-02 | 3.25E-02 | -2.76E-02 |
| 4 | -3.21 | -3.21E-02 | -1.96E-02 | 1.07E-02 | -1.09E-02 |
| 5 | -10 | -4.82E-02 | 2.05E-02 | -7.3E-03 | 3.55E-03 |
| 6 | -0.439 | -6.67E-02 | 2.52E-02 | -9.94E-03 | 3.69E-03 |
| 7 | 10 | -4.01E-02 | 2.81E-02 | -2.72E-02 | 4.82E-03 |
| 8 | -3.056 | -4.947E-02 | 3.05E-02 | -1.96E-02 | 3.13E-03 |
| 9 | -2.744 | 1.39E-01 | -1.27E-01 | 4.06E-02 | -5.15E-03 |
| 10 | -10 | 5.09E-02 | -2.97E-02 | 5.22E-03 | -3.83E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.92 | mm | 0.0157 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants, stop.
- The diaphragm lies between the first and second lens at a position that is not printed; it is put
  on surface 2, the rear face of the first lens.
