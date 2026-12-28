# Miniature camera lens, 3 elements, 3.62 mm, f/2.84

- lens: US8558939B2/example-6
- source: US8558939B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.62
- f_number: 2.84
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Image pickup lens
and image pickup apparatus". It has 3 elements and 6 aspheric surfaces. The focal length is 3.62 mm
at f/2.84.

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
| 2 | infinity | -0.23 | air | stop |
| 3 | 1.031 | 0.66 | 1.5802 / 56.3 | element 1, asphere |
| 4 | 1.882 | 0.58 | air | asphere |
| 5 | -2.097 | 0.4 | 1.8047 / 24.3 | element 2, asphere |
| 6 | -2.27 | 0.7 | air | asphere |
| 7 | 7.62 | 0.54 | 1.5802 / 56.3 | element 3, asphere |
| 8 | 2.586 | 0.18 | air | asphere |
| 9 | infinity | 0.15 | 1.5139 / 60.7 |  |
| 10 | infinity | 0.1 | air |  |
| 11 | infinity | 0.5 | 1.4692 / 61.7 |  |
| 12 | infinity | 0.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.12989 | 3.5854E-02 | 8.1004E-02 | -1.8889E-02 | 1.9757E-01 | -2.7042E-01 | 4.6853E-01 | 0 |
| 4 | 6.9301 | 3.334E-02 | -6.6075E-02 | 4.2942E-01 | -3.6034E-01 | -2.0868E+00 | 5.9938E+00 | 0 |
| 5 | -14.263 | -3.1713E-01 | 2.8982E-01 | -4.618E-01 | -3.7387E-01 | -3.5973E-01 | 5.8538E+00 | -7.5098E+00 |
| 6 | -4.4822 | -8.5434E-02 | 6.9014E-02 | -4.2386E-02 | 8.8534E-03 | 2.3549E-02 | 9.0293E-02 | -8.8386E-02 |
| 7 | -50 | -1.5163E-01 | 4.0238E-02 | -2.5854E-03 | 1.4934E-03 | 5.404E-05 | -2.8551E-04 | 4.4231E-05 |
| 8 | -6.6972 | -1.0839E-01 | 2.7237E-02 | -1.0388E-02 | 1.9397E-03 | 1.5579E-04 | -1.2433E-04 | 1.5264E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.62 | mm | 0.0145 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.12 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Image height 2.24 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
- **Doubtful value** `bf` (calculated 0.107625): fB printed to two decimals as a design value;
  paraxial focus of the printed table is 0.1076.
