# Miniature camera lens, 6 elements, 5.49 mm, f/2.7

- lens: US9341822B2/example-4
- source: US9341822B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.49
- f_number: 2.7
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 5.49 mm at f/2.7, with a half field of 32.5 degrees.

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
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.919 | 0.311 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 2.972 | 0.059 | air | stop, asphere |
| 3 | 3.227 | 0.597 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -3.911 | 0.03 | air | asphere |
| 5 | 11.449 | 0.25 | 1.6355 / 24 | element 3, asphere |
| 6 | 3.477 | 1.824 | air | asphere |
| 7 | -2.256 | 0.328 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -1.706 | 0.01 | air | asphere |
| 9 | 2.568 | 0.52 | 1.6142 / 26 | element 5, asphere |
| 10 | 2.272 | 0.42 | air | asphere |
| 11 | -2.623 | 0.49 | 1.5346 / 56.1 | element 6, asphere |
| 12 | -108.154 | 0.04 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.915 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.446E-02 | 2.265E-03 | -6.239E-02 | 4.824E-02 | -3.062E-04 | -1.524E-02 | 4.143E-03 |
| 2 | 0 | -7.225E-02 | -8.484E-02 | -1.71E-02 | 2.743E-02 | 5.023E-02 | -5.745E-02 | 1.454E-02 |
| 3 | 0 | 4.777E-02 | -5.361E-02 | 1.061E-03 | 6.257E-03 | 1.947E-02 | -1.491E-02 | -2.018E-03 |
| 4 | 0 | 2.522E-02 | -1.962E-03 | 5.473E-03 | -1.738E-02 | 4.681E-03 | -7.421E-04 | -1.111E-03 |
| 5 | 0 | -1.372E-01 | 2.81E-02 | -1.443E-03 | 9.473E-04 | 1.368E-02 | -9.705E-03 | 1.879E-03 |
| 6 | 0 | -1.405E-01 | 5.035E-02 | -5.014E-04 | 1.135E-04 | -5.309E-03 | 7.228E-03 | -2.74E-03 |
| 7 | 0 | 1.023E-01 | -8.409E-02 | 7.439E-02 | -7.942E-02 | 5.363E-02 | -2.355E-02 | 4.053E-03 |
| 8 | 0 | 7.354E-02 | 1.479E-02 | -6.064E-03 | 1.766E-03 | -5.416E-03 | 1.719E-03 | 3.61E-06 |
| 9 | 0 | -1.471E-01 | 3.398E-02 | 2.887E-03 | -7.167E-03 | 1.329E-03 | 2.112E-04 | -5.826E-05 |
| 10 | 0 | -1.794E-01 | 4.56E-02 | -1.14E-02 | 1.081E-03 | 2.544E-04 | -6.744E-05 | 3.371E-06 |
| 11 | 0 | -1.18E-02 | 1.648E-02 | -3.28E-03 | 5.656E-04 | -7.795E-05 | 2.67E-06 | 3.494E-07 |
| 12 | 0 | -2.65E-02 | 2.137E-02 | -5.791E-03 | 5.614E-04 | 1.252E-05 | -5.831E-06 | 2.817E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.49 | mm | 0.022 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
