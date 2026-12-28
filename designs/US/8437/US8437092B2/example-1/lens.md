# Miniature camera lens, 5 elements, 3.89 mm, f/2

- lens: US8437092B2/example-1
- source: US8437092B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.89
- f_number: 2
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Optical unit and image pickup
apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 3.89 mm at f/2, with a
half field of 30.5 degrees.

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
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.567 | 0.597 | 1.531 / 56 | element 1, asphere |
| 2 | 7.004 | 0.22 | air | stop, asphere |
| 3 | 8.844 | 0.868 | 1.531 / 56 | element 2, asphere |
| 4 | -2.099 | 0.05 | air | asphere |
| 5 | -57.908 | 0.508 | 1.632 / 23 | element 3, asphere |
| 6 | 2.275 | 0.548 | air | asphere |
| 7 | -17.797 | 0.931 | 1.807 / 40.9 | element 4, asphere |
| 8 | -1.69 | 0.477 | air | asphere |
| 9 | -1.045 | 0.5 | 1.531 / 56 | element 5, asphere |
| 10 | -1100 | 0.1 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 |  |
| 12 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.69 | -1.421E-02 | -1.72E-03 | 1.6E-03 | 1.09E-03 |
| 2 | 10 | -4.29E-03 | -3.09E-04 | 2.17E-02 | -7.21E-03 |
| 3 | -1.339 | -4.4E-02 | -3.46E-02 | 2.94E-02 | -3.66E-02 |
| 4 | -1.765 | -3.926E-02 | -2.36E-02 | 1.1E-02 | -1.16E-02 |
| 5 | -10 | -5.17E-02 | 3.13E-02 | -1.09E-02 | 4.61E-03 |
| 6 | -0.0137 | -5.64E-02 | 3.26E-02 | -1.59E-02 | 5.48E-03 |
| 7 | 10 | -1.88E-02 | 1.27E-02 | -1.1E-02 | -2.14E-04 |
| 8 | -4.062 | -4.64E-02 | 2.98E-02 | -1.47E-02 | 1.72E-03 |
| 9 | -1.339 | 1.81E-01 | -1.16E-01 | 3.04E-02 | -3.52E-03 |
| 10 | 10 | 4.07E-02 | -2.456E-02 | 4.05E-03 | -3.13E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.89 | mm | 0.0156 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
- The diaphragm lies between the first and second lens at a position that is not printed; it is put
  on surface 2, the rear face of the first lens.
