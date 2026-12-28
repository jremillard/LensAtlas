# Miniature camera lens, 6 elements, 4.156 mm, f/3.2

- lens: US8917455B2/embodiment-3
- source: US8917455B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.156
- f_number: 3.2
- half_field_deg: 38.57
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Variable power optical system and
image pickup apparatus having the same". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.156 mm at f/3.2, with a half field of 38.57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.568 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -51.6608 | 0.55 | 1.53071 / 55.67 | element 1, asphere |
| 2 | 3.8768 | 3.202 | air | asphere |
| 3 | 4.5535 | 0.7634 | 1.63493 / 23.89 | element 2, asphere |
| 4 | 8.1682 | 3.82 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 2.2847 | 1.211 | 1.53071 / 55.67 | element 3, asphere |
| 7 | -4.8589 | 0.2 | air | asphere |
| 8 | 27.5864 | 0.5 | 1.63493 / 23.89 | element 4, asphere |
| 9 | 1.9602 | 0.5251 | air | asphere |
| 10 | 1.9235 | 0.71 | 1.53071 / 55.67 | element 5, asphere |
| 11 | 1.9019 | 0.909 | air | asphere |
| 12 | 13.5849 | 1.5632 | 1.63493 / 23.89 | element 6, asphere |
| 13 | -23.9264 | 1.2468 | air | asphere |
| 14 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 5 | -2.36892E-03 | 2.28612E-04 | -5.01395E-06 |
| 2 | -5 | 6.35893E-03 | -6.43852E-04 | 6.13916E-05 |
| 3 | -4.992 | 2.91448E-03 | -7.05027E-04 | 8.6567E-05 |
| 4 | -1.084 | -3.57126E-03 | -4.87021E-05 | 6.46356E-05 |
| 6 | -1.312 | 5.44552E-03 | 3.11419E-03 | -8.98067E-04 |
| 7 | -4.146 | 2.83431E-02 | -1.0009E-02 | 6.33877E-04 |
| 8 | 0 | 2.55526E-02 | -8.57471E-03 | 0 |
| 9 | -3.832 | 3.21058E-02 | 7.16734E-03 | 7.08642E-04 |
| 10 | -3.755 | -1.67129E-02 | -5.64958E-03 | 3.2829E-03 |
| 11 | -1.122 | -4.68131E-02 | 2.86083E-03 | 8.24444E-04 |
| 12 | 0.756 | -3.58875E-03 | 7.72697E-04 | -1.41169E-05 |
| 13 | -5 | -5.333E-03 | 7.14335E-04 | 2.85829E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.156 | mm | 0.0166 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.911 | mm | 0.00764 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.568 deg | 2.9 | mm | 0.058 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf` (calculated 1.94512): printed BF 1.911 is the air distance to the image
  plane (spaces and plate add up to it); the paraxial focus of the data is 1.945.
