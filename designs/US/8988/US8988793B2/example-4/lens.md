# Miniature camera lens, 5 elements, 6.207 mm, f/3.79

- lens: US8988793B2/example-4
- source: US8988793B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.207
- f_number: 3.79
- half_field_deg: 24.28
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 6.207 mm at f/3.79, with a half field of 24.28 degrees.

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
- Half field: 24.28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.594 | 0.899 | 1.5346 / 56 | element 1, stop, asphere |
| 2 | -6.338 | 0.049 | air | asphere |
| 3 | 7.593 | 0.407 | 1.6142 / 26 | element 2, asphere |
| 4 | 1.281 | 0.475 | air | asphere |
| 5 | 4.458 | 0.592 | 1.5346 / 56 | element 3, asphere |
| 6 | 5.494 | 0.618 | air | asphere |
| 7 | -3.959 | 0.482 | 1.6142 / 26 | element 4, asphere |
| 8 | -4.223 | 0.192 | air | asphere |
| 9 | 3.908 | 0.852 | 1.5346 / 56 | element 5, asphere |
| 10 | 2.645 | 0.235 | air | asphere |
| 11 | infinity | 0.3 | 1.5163 / 64.12 |  |
| 12 | infinity | 1.001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.075E-04 | 6.187E-03 | 1.284E-02 | -4.704E-03 | 0 | 0 | 0 |
| 2 | 0 | 1.53E-01 | 1.715E-01 | -4.549E-01 | 2.515E-01 | 0 | 0 | 0 |
| 3 | 0 | 4.82E-02 | 2.777E-01 | -5.954E-01 | 2.648E-01 | 0 | 0 | 0 |
| 4 | 0 | -1.467E-01 | 4.135E-01 | -5.821E-01 | 2.475E-01 | 0 | 0 | 0 |
| 5 | 0 | -8.933E-02 | 1.622E-01 | -6.379E-02 | 2.913E-03 | 0 | 0 | 0 |
| 6 | 0 | -7.999E-02 | 1.406E-01 | -2.176E-01 | 2.425E-01 | -1.261E-01 | 2.61E-02 | -1.113E-03 |
| 7 | 0 | 1.641E-01 | -2.353E-01 | 1.446E-01 | -5.362E-02 | -7.907E-03 | 1.249E-02 | -2.055E-03 |
| 8 | 0 | -2.186E-02 | 3.785E-02 | -4.121E-02 | 1.436E-02 | -3.702E-03 | 1.329E-03 | -1.831E-04 |
| 9 | -149.7 | -3.066E-01 | 1.696E-01 | -4.33E-02 | 2.012E-03 | 8.54E-04 | 1.332E-04 | -5.106E-05 |
| 10 | -58.78 | -1.709E-01 | 7.618E-02 | -2.994E-02 | 9.138E-03 | -1.841E-03 | 1.982E-04 | -9.281E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.207 | mm | 0.0248 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
