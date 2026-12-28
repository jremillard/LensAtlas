# Miniature camera lens, 5 elements, 4.674 mm, f/2

- lens: US8917457B2/example-5
- source: US8917457B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.674
- f_number: 2
- half_field_deg: 37.63
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Imaging lens,
imaging optical device, and digital equipment". It has 5 elements and 10 aspheric surfaces. The
focal length is 4.674 mm at f/2, with a half field of 37.63 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.635 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.227 | 0.506 | 1.5447 / 56.15 | element 1, asphere |
| 2 | -17.428 | 0.011 | air | asphere |
| 3 | infinity | 0.081 | air | stop |
| 4 | 2.09 | 0.174 | 1.632 / 23.41 | element 2, asphere |
| 5 | 1.313 | 0.627 | air | asphere |
| 6 | -50.187 | 1.689 | 1.51731 / 66.05 | element 3, asphere |
| 7 | -2.094 | 0.1 | air | asphere |
| 8 | -1.529 | 0.77 | 1.5447 / 56.15 | element 4, asphere |
| 9 | -1.278 | 0.167 | air | asphere |
| 10 | 10.344 | 0.927 | 1.5447 / 56.15 | element 5, asphere |
| 11 | 1.329 | 1.161 | air | asphere |
| 12 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.7212 | 1.2075E-03 | -1.5473E-03 | 7.3045E-04 | -7.7458E-04 | 1.0129E-03 | -1.2289E-04 |
| 2 | -50 | 1.1692E-02 | 4.2697E-02 | -6.6919E-02 | 4.9147E-02 | -1.7333E-02 | 2.2953E-03 |
| 4 | -17.665 | -1.068E-02 | 2.8697E-02 | -1.5939E-02 | -6.0467E-03 | 8.2962E-03 | -2.8954E-03 |
| 5 | -6.2748 | 4.1661E-02 | -8.3601E-03 | 2.9103E-02 | -3.0547E-02 | 1.407E-02 | -2.2202E-03 |
| 6 | -50 | -2.8994E-02 | 9.8911E-03 | -2.2193E-02 | 2.4856E-02 | -1.6524E-02 | 4.311E-03 |
| 7 | -0.061896 | 6.1453E-03 | 7.5631E-03 | -1.2454E-02 | 7.0315E-03 | -2.0549E-03 | 2.59E-04 |
| 8 | -2.3013 | 2.3444E-02 | -1.4759E-02 | 5.5224E-03 | -1.272E-03 | 3.7309E-04 | -4.7435E-05 |
| 9 | -3.5773 | -2.2167E-02 | 9.3315E-03 | -1.7718E-03 | 5.5149E-04 | -1.4996E-05 | -7.829E-06 |
| 10 | -79.56 | -5.685E-02 | 5.6706E-03 | 6.9664E-04 | -1.4444E-04 | 1.676E-05 | -1.2275E-06 |
| 11 | -5.9437 | -2.8016E-02 | 5.3621E-03 | -8.949E-04 | 9.628E-05 | -5.9087E-06 | 1.5574E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.674 | mm | 0.0187 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.326 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.635 deg | 3.658 | mm | 0.0732 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
