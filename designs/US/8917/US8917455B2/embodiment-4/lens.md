# Miniature camera lens, 7 elements, 3.754 mm, f/3.2

- lens: US8917455B2/embodiment-4
- source: US8917455B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.754
- f_number: 3.2
- half_field_deg: 41.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Variable power optical system and
image pickup apparatus having the same". It has 7 elements and 12 aspheric surfaces. The focal
length is 3.754 mm at f/3.2, with a half field of 41.45 degrees.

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
- Half field: 41.4525 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.9824 | 0.4982 | 1.9027 / 31 | element 1, asphere |
| 2 | 2.6593 | 0.5867 | air | asphere |
| 3 | 3.7965 | 0.6883 | 2.10223 / 16.77 | element 2, asphere |
| 4 | 5.943 | 3.931 | air | asphere |
| 5 | 2.1596 | 0.9525 | 1.59201 / 67.02 | element 3, asphere |
| 6 | -48.6138 | 0.2 | air | asphere |
| 7 | infinity | 0 | air | stop |
| 8 | 6.5103 | 0.6801 | 1.85135 / 40.1 | element 4, asphere |
| 9 | -7.3491 | 0.5708 | 1.82114 / 24.06 | element 5 |
| 10 | 5.5872 | 1.026 | air | asphere |
| 11 | -4.6844 | 0.4504 | 1.77377 / 47.17 | element 6, asphere |
| 12 | 100.7637 | 1.626 | air | asphere |
| 13 | -13.7627 | 0.8839 | 1.9027 / 31 | element 7, asphere |
| 14 | -5.1236 | 0.2065 | air | asphere |
| 15 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -397.963 | 6.59381E-03 | -1.17236E-03 | 5.02427E-05 |
| 2 | 0.088 | -6.56207E-03 | 3.84046E-03 | -7.40701E-04 |
| 3 | -7.634 | -3.69106E-03 | 1.79132E-03 | -1.86618E-04 |
| 4 | -23.212 | -5.6226E-03 | 5.95203E-04 | -6.89594E-05 |
| 5 | -0.956 | 2.77532E-03 | 7.11842E-04 | 9.68824E-05 |
| 6 | 218.608 | -1.28903E-02 | 7.79247E-03 | -1.56315E-03 |
| 8 | 0.801 | -2.76409E-03 | 7.97038E-03 | -2.01303E-03 |
| 10 | -38.926 | 6.44034E-02 | -6.22281E-03 | 1.13101E-02 |
| 11 | -3.245 | 4.36822E-03 | -5.62552E-03 | -2.76127E-03 |
| 12 | -575054.125 | 1.94775E-02 | -8.94047E-03 | 3.15805E-04 |
| 13 | -0.78 | 4.95196E-03 | -1.14942E-03 | 9.4315E-05 |
| 14 | -2.819 | 1.17394E-02 | -2.72948E-03 | 1.79738E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.754 | mm | 0.015 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.804 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.4525 deg | 2.9 | mm | 0.058 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: with the numbers of this file the picture is not sharp, also on the axis. A number in
  the patent is probably misprinted. No single change is proven, so nothing was changed. A8 =
  -9.68824E-05 on surface 5 would make it sharper.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf` (calculated 0.849928): printed BF 0.804 is the air distance to the image
  plane (spaces and plate add up to it); the paraxial focus of the data is 0.850.
