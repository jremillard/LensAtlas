# Miniature camera lens, 3 elements, 4.6 mm, f/4.12

- lens: US7486328B2/example-4
- source: US7486328B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.6
- f_number: 4.12
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Picture-taking lens, image
pick-up unit and hand-held device". It has 3 elements and 6 aspheric surfaces. The focal length is
4.6 mm at f/4.12.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.166 | 0.57 | 1.5318 / 56 | element 1, asphere |
| 2 | 3.415 | 0.34 | air | asphere |
| 3 | infinity | 0.67 | air | stop in the patent, stop |
| 4 | -0.975 | 1.19 | 1.5318 / 56 | 3 in the patent, element 2, asphere |
| 5 | -1.183 | 0.1 | air | 4 in the patent, asphere |
| 6 | -14.827 | 1.42 | 1.583 / 30 | 5 in the patent, element 3, asphere |
| 7 | 4.917 | 0.2 | air | 6 in the patent, asphere |
| 8 | infinity | 0.5 | 1.51633 / 64.1 | 7 in the patent |
| 9 | infinity | 0.455468 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.68632 | 4.6198E-02 | 2.2173E-02 | 5.8007E-02 | -6.3581E-02 | 2.0088E-02 |
| 2 | 0.23185 | -8.0039E-03 | 1.6438E-02 | -6.1975E-02 | 3.6836E-02 | 0 |
| 4 | 0.91535 | -9.5458E-02 | 3.003E-01 | -6.6302E-01 | 6.1422E-01 | 0 |
| 5 | -3.0283 | -1.2399E-01 | 5.8553E-02 | -3.4044E-02 | 1.1351E-02 | -2.1894E-03 |
| 6 | -49.926 | 1.6288E-02 | -4.2528E-04 | -8.3924E-04 | 1.868E-04 | -1.2872E-05 |
| 7 | -6.5053 | -5.9901E-02 | 1.9001E-02 | -3.7514E-03 | 3.8067E-04 | -1.5381E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.6 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.46 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Image height 2.8 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
