# Miniature camera lens, 3 elements, 3.71 mm, f/2.88

- lens: US8558939B2/example-4
- source: US8558939B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.71
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Image pickup lens
and image pickup apparatus". It has 3 elements and 6 aspheric surfaces. The focal length is 3.71 mm
at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 2 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air |  |
| 2 | infinity | -0.22 | air | stop |
| 3 | 1.046 | 0.64 | 1.5802 / 56.3 | element 1, asphere |
| 4 | 2.349 | 0.55 | air | asphere |
| 5 | -2.623 | 0.5 | 1.8047 / 24.3 | element 2, asphere |
| 6 | -5.254 | 0.45 | air | asphere |
| 7 | 3.543 | 0.77 | 1.5802 / 56.3 | element 3, asphere |
| 8 | 2.227 | 0.18 | air | asphere |
| 9 | infinity | 0.15 | 1.5139 / 60.7 |  |
| 10 | infinity | 0.18 | air |  |
| 11 | infinity | 0.5 | 1.5204 / 52 |  |
| 12 | infinity | 0.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.18419 | 3.0273E-02 | 7.456E-02 | -6.5954E-02 | 8.1976E-02 | 8.6558E-02 | 1.8458E-01 | 0 |
| 4 | 10.553 | -2.4998E-02 | -1.38E-01 | 3.8914E-01 | -6.8935E-01 | -2.6705E+00 | 4.2813E+00 | 0 |
| 5 | -32.944 | -3.9851E-01 | 1.7092E-01 | -7.4197E-01 | 1.8564E-01 | 2.0367E+00 | -2.3722E+00 | -1.0792E+01 |
| 6 | 12.434 | -1.1677E-01 | 7.1559E-02 | 3.1016E-03 | 2.0201E-02 | -1.4425E-02 | -1.7903E-02 | 2.4104E-02 |
| 7 | -50 | -1.7378E-01 | 3.9679E-02 | 4.436E-03 | 1.1508E-03 | -1.7953E-04 | -3.1225E-04 | 3.6588E-05 |
| 8 | -15.765 | -8.5782E-02 | 9.6683E-03 | -1.4974E-03 | 1.3844E-04 | -1.8312E-05 | -4.1008E-05 | 1.0859E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.71 | mm | 0.0148 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.12 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 2.24 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
- **Doubtful value** `bf` (calculated 0.10675): fB printed to two decimals as a design value;
  paraxial focus of the printed table is 0.1068.
