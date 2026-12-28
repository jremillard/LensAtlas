# Miniature camera lens, 6 elements, 4.114 mm, f/2.1

- lens: US10935764B2/embodiment-3
- source: US10935764B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.114
- f_number: 2.1
- half_field_deg: 43.39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.114 mm at f/2.1, with a half field of
43.39 degrees.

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
- Half field: 43.39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.18 | air | stop in the patent, stop |
| 2 | 1.991 | 0.44 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 7.35 | 0.035 | air | 2 in the patent, asphere |
| 4 | 4.057 | 0.29 | 1.9229 / 18.9 | 3 in the patent, element 2, asphere |
| 5 | 3.276 | 0.382 | air | 4 in the patent, asphere |
| 6 | -4.549 | 0.22 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -32.826 | 0.036 | air | 6 in the patent, asphere |
| 8 | 8.399 | 0.574 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -5.945 | 0.731 | air | 8 in the patent, asphere |
| 10 | 8.442 | 0.675 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.21 | 0.793 | air | 10 in the patent, asphere |
| 12 | -1.896 | 0.23 | 1.713 / 53.87 | 11 in the patent, element 6, asphere |
| 13 | 6.584 | 0.115 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.21221 | 9.4342E-03 | 1.0623E-02 | -2.3677E-02 | 1.9546E-02 | -2.8426E-03 | -6.2988E-03 | 3.506E-03 |
| 3 | -139.16 | -5.2139E-03 | -8.2409E-03 | 1.7046E-02 | 5.468E-03 | -2.5878E-03 | 2.0781E-03 | 9.5896E-04 |
| 4 | -11.033 | -2.4471E-02 | 1.2469E-02 | 1.2509E-02 | 4.7338E-03 | 2.9208E-03 | -1.7142E-03 | 4.4822E-03 |
| 5 | 5.1177 | -3.7508E-02 | -1.6926E-02 | 2.5872E-03 | -5.0153E-04 | -4.4679E-03 | -9.4889E-03 | 9.756E-03 |
| 6 | 12.627 | -1.5385E-02 | -6.8074E-02 | 1.6074E-03 | 1.1445E-02 | -4.1369E-02 | -4.4489E-02 | 4.8445E-02 |
| 7 | 702.06 | -6.6311E-02 | 3.0036E-02 | 8.9629E-03 | -1.6957E-02 | 7.1575E-03 | -1.7545E-03 | 2.0878E-03 |
| 8 | -169.11 | -1.0347E-01 | 5.7069E-02 | -1.4444E-03 | -3.7673E-03 | -4.1557E-04 | 3.7494E-04 | 1.3885E-04 |
| 9 | -0.31008 | -7.8297E-02 | 5.0336E-04 | -1.9932E-03 | 1.1834E-03 | -3.0809E-04 | 3.5085E-04 | 3.124E-04 |
| 10 | -72.344 | -2.1768E-02 | 4.5853E-03 | -2.8746E-03 | 3.2458E-04 | -3.9633E-05 | -5.328E-06 | 2.6888E-06 |
| 11 | -0.37356 | 2.8765E-02 | 4.9999E-03 | -1.8282E-03 | 2.4143E-04 | -3.6209E-06 | -2.1435E-07 | -1.1305E-07 |
| 12 | -3.8772 | -3.8895E-02 | 7.6139E-03 | 1.1372E-04 | -6.5318E-05 | -7.7701E-06 | 1.5888E-06 | -6.1797E-08 |
| 13 | 3.143 | -3.528E-02 | 4.1628E-03 | -3.2102E-04 | 7.8129E-06 | -3.959E-06 | 7.2384E-07 | -3.5774E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.114 | mm | 0.0165 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
