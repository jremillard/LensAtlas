# Miniature camera lens, 3 elements, 3.47 mm, f/2.8

- lens: US8625207B2/data-4
- source: US8625207B2
- example: Numerical Value Data 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.47
- f_number: 2.8
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Wide angle optical system and image
pickup apparatus using the same". It has 3 elements and 6 aspheric surfaces. The focal length is
3.47 mm at f/2.8, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.24 | air | stop |
| 2 | 2.323 | 0.94 | 1.52559 / 56.45 | element 1, asphere |
| 3 | -1.684 | 0.25 | air | asphere |
| 4 | -0.771 | 0.48 | 1.58393 / 30.21 | element 2, asphere |
| 5 | -1.418 | 0.71 | air | asphere |
| 6 | 1.647 | 0.66 | 1.52559 / 56.45 | element 3, asphere |
| 7 | 1.42 | 0.5 | air | asphere |
| 8 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 9 | infinity | 0.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.373 | -6.48922E-02 | -7.14622E-02 | -3.64287E-02 | 6.17409E-02 |
| 3 | 0 | -4.68358E-02 | 2.92909E-02 | 2.90073E-02 | -8.75951E-03 |
| 4 | -1.002 | 4.06561E-01 | -1.21298E-02 | -2.79473E-02 | 3.67448E-03 |
| 5 | -0.959 | 2.538E-01 | 6.85022E-02 | -5.74446E-02 | 1.1539E-02 |
| 6 | -5.072 | -2.83124E-02 | -1.16295E-02 | 3.75786E-03 | -3.02246E-04 |
| 7 | -4.453 | -2.25374E-02 | -7.90523E-03 | 2.0471E-03 | -1.94628E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.47 | mm | 0.0139 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.34 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 2.8 | mm | 0.056 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `bf` (calculated 1.36341): the table gives 0.50 + 0.50/1.51633 + 0.54 = 1.37
  (paraxial 1.363), not the printed 1.34.
