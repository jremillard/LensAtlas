# Miniature camera lens, 7 elements, 3.754 mm, f/3.2

- lens: US8917455B2/embodiment-2
- source: US8917455B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.754
- f_number: 3.2
- half_field_deg: 41.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Variable power optical system and
image pickup apparatus having the same". It has 7 elements and 12 aspheric surfaces. The focal
length is 3.754 mm at f/3.2, with a half field of 41.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.3455 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.1191 | 0.55 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 2.533 | 0.5132 | air | asphere |
| 3 | 3.1051 | 0.8424 | 1.82114 / 24.06 | element 2, asphere |
| 4 | 5.5712 | 3.931 | air | asphere |
| 5 | 2.0868 | 1.072 | 1.59201 / 67.02 | element 3, asphere |
| 6 | -181.2845 | 0.2 | air | asphere |
| 7 | infinity | 0 | air | stop |
| 8 | 5.2934 | 0.6793 | 1.85135 / 40.1 | element 4, asphere |
| 9 | -9.4008 | 0.4687 | 1.82114 / 24.06 | element 5 |
| 10 | 4.3096 | 0.964 | air | asphere |
| 11 | -4.5361 | 0.4 | 1.77377 / 47.17 | element 6, asphere |
| 12 | -4863.2721 | 1.581 | air | asphere |
| 13 | -15.0779 | 0.896 | 1.82114 / 24.06 | element 7, asphere |
| 14 | -4.9623 | 0.2027 | air | asphere |
| 15 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 9.975 | 5.45942E-03 | -1.17913E-03 | 6.14112E-05 |
| 2 | 0.028 | -5.9245E-03 | 3.5436E-03 | -7.18809E-04 |
| 3 | -4.944 | -2.93256E-03 | 2.56724E-03 | -1.5262E-04 |
| 4 | -16.419 | -5.87501E-03 | 9.32666E-04 | 4.10944E-05 |
| 5 | -0.869 | 3.97321E-03 | 4.4662E-04 | 3.23707E-04 |
| 6 | -9645.985 | -2.36383E-02 | 1.14055E-02 | -2.04346E-03 |
| 8 | -2.017 | -1.25319E-02 | 1.0483E-02 | -2.75134E-03 |
| 10 | -37.283 | 8.97816E-02 | -2.64567E-02 | 2.13844E-02 |
| 11 | -3.217 | 3.81585E-03 | -1.49213E-02 | 1.03508E-03 |
| 12 | -14369395.106 | 1.4317E-02 | -1.10677E-02 | 1.12467E-03 |
| 13 | -1.99 | 5.0005E-03 | -1.15848E-03 | 9.16097E-05 |
| 14 | -2.578 | 1.1615E-02 | -2.73641E-03 | 1.80048E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.754 | mm | 0.015 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.801 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.3455 deg | 2.9 | mm | 0.058 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf` (calculated 0.823507): printed BF 0.801 is the air distance to the image
  plane (spaces and plate add up to it); the paraxial focus of the data is 0.824.
