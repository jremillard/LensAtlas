# Miniature camera lens, 5 elements, 4.831 mm, f/2.4

- lens: USRE47027E/example-1
- source: USRE47027E
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.831
- f_number: 2.4
- half_field_deg: 30.52
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 4.831 mm at f/2.4, with a half field of 30.52 degrees.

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
- Half field: 30.52 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.245 | air | stop in the patent, stop |
| 2 | 1.922 | 0.6719 | 1.5346 / 56.2 | 1 in the patent, element 1, asphere |
| 3 | -5.167 | 0.023 | air | 2 in the patent, asphere |
| 4 | 7.038 | 0.387 | 1.6142 / 25.6 | 3 in the patent, element 2, asphere |
| 5 | 1.62 | 0.556 | air | 4 in the patent, asphere |
| 6 | 8.503 | 0.469 | 1.5346 / 56.2 | 5 in the patent, element 3, asphere |
| 7 | -50 | 0.4395 | air | 6 in the patent, asphere |
| 8 | -1.721 | 0.59 | 1.5346 / 56.2 | 7 in the patent, element 4, asphere |
| 9 | -0.973 | 0.12 | air | 8 in the patent, asphere |
| 10 | 11.94 | 0.5328 | 1.5346 / 56.2 | 9 in the patent, element 5, asphere |
| 11 | 1.387 | 0.5 | air | 10 in the patent, asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 | 11 in the patent |
| 13 | infinity | 1.004 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.9 | 1.43E-02 | -1.08E-02 | 5.887E-03 | -2.142E-03 | -1.326E-03 | -3.454E-03 |
| 3 | -104.7 | 9.432E-03 | 1.86E-02 | -3.02E-02 | -1.02E-02 | 7.164E-03 | -1.107E-03 |
| 4 | 14.8 | -2.2E-02 | 6.65E-02 | -5.38E-02 | 1.54E-03 | -8.125E-05 | 5.368E-03 |
| 5 | -0.559 | -1.289E-01 | 1.729E-01 | -1.069E-01 | 3.12E-02 | -3.246E-03 | 3.809E-03 |
| 6 | -300 | -4.32E-02 | -2.42E-02 | 1.13E-02 | 6.194E-03 | 3.31E-03 | -6.472E-04 |
| 7 | 0 | -8.46E-02 | 5.24E-02 | -4.56E-02 | 1.72E-02 | -6.281E-04 | 6.879E-04 |
| 8 | 0.41 | 3.59E-02 | 8.68E-02 | -5.01E-02 | 1.41E-02 | -4.669E-04 | 0 |
| 9 | -2.797 | -1.37E-02 | -5.428E-03 | 2.02E-02 | -3.985E-03 | -6.448E-04 | 1.466E-04 |
| 10 | 14.901 | -7.79E-02 | -6.999E-03 | 3.258E-03 | 6.719E-04 | -1.351E-05 | -2.811E-05 |
| 11 | -10.1 | -7.84E-02 | 1.9E-02 | -5.454E-03 | 9.781E-04 | -8.262E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.831 | mm | 0.0193 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, number of
  surfaces.
- The aperture stop stands 0.245 mm behind the vertex of surface 1.
