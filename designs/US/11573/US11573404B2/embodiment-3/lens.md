# Miniature camera lens, 6 elements, 5.575 mm, f/1.93

- lens: US11573404B2/embodiment-3
- source: US11573404B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.575
- f_number: 1.93
- half_field_deg: 38.74
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 5.575 mm at f/1.93, with a half field
of 38.74 degrees.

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
- Half field: 38.74 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.638 | air | stop in the patent, stop |
| 2 | 1.918 | 0.888 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 7.296 | 0.119 | air | 2 in the patent, asphere |
| 4 | 5.847 | 0.288 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 3.191 | 0.431 | air | 4 in the patent, asphere |
| 6 | 13.045 | 0.4 | 1.6153 / 25.94 | 5 in the patent, element 3, asphere |
| 7 | 14.409 | 0.161 | air | 6 in the patent, asphere |
| 8 | -64.152 | 0.4 | 1.6359 / 23.82 | 7 in the patent, element 4, asphere |
| 9 | -122.341 | 0.299 | air | 8 in the patent, asphere |
| 10 | -20.615 | 0.936 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -4.15 | 0.665 | air | 10 in the patent, asphere |
| 12 | 4.295 | 0.728 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 1.712 | 0.6 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 | 13 in the patent |
| 15 | infinity | 0.372 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.78292 | 5.7501E-03 | 5.174E-02 | -1.2912E-01 | 1.9587E-01 | -1.8095E-01 | 1.0461E-01 | -3.7129E-02 |
| 3 | 0 | -5.1508E-02 | 5.4857E-02 | -4.4826E-02 | 3.1584E-02 | -1.1562E-02 | -4.4643E-03 | 6.8883E-03 |
| 4 | 0 | -7.2992E-02 | 4.3078E-02 | 1.1152E-01 | -2.8565E-01 | 3.5929E-01 | -2.7897E-01 | 1.3418E-01 |
| 5 | 0 | -4.7217E-02 | 1.341E-01 | -2.9996E-01 | 6.7187E-01 | -9.6617E-01 | 8.7077E-01 | -4.797E-01 |
| 6 | 0 | -7.4885E-02 | 1.0511E-01 | -3.0798E-01 | 5.927E-01 | -7.4651E-01 | 5.9715E-01 | -2.8708E-01 |
| 7 | 0 | -9.2006E-02 | 2.6113E-02 | 2.248E-02 | -1.6362E-01 | 2.9479E-01 | -2.7777E-01 | 1.5313E-01 |
| 8 | 0 | -1.0004E-01 | 6.0673E-02 | -6.275E-02 | 4.3723E-02 | -1.2629E-02 | 6.8599E-03 | -6.0545E-03 |
| 9 | 0 | -7.3072E-02 | 6.1945E-02 | -6.6439E-02 | 5.7177E-02 | -2.7498E-02 | 7.1978E-03 | -9.6277E-04 |
| 10 | 0 | -3.548E-02 | 2.3753E-02 | -2.5175E-02 | 1.4708E-02 | -4.6335E-03 | 9.3742E-04 | -1.4578E-04 |
| 11 | 0 | -2.5637E-02 | 3.0327E-02 | -1.9364E-02 | 7.2925E-03 | -1.7748E-03 | 3.2101E-04 | -4.5266E-05 |
| 12 | 0 | -1.4726E-01 | 6.8428E-02 | -2.4542E-02 | 6.1125E-03 | -9.9488E-04 | 1.0331E-04 | -6.5944E-06 |
| 13 | -5.8653 | -5.0099E-02 | 1.9167E-02 | -5.3195E-03 | 1.0031E-03 | -1.2892E-04 | 1.1081E-05 | -6.0662E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 7.4498E-03 | -6.5245E-04 |
| 3 | -2.7846E-03 | 3.9068E-04 |
| 4 | -3.6558E-02 | 4.2952E-03 |
| 5 | 1.5085E-01 | -2.0906E-02 |
| 6 | 7.5793E-02 | -8.4319E-03 |
| 7 | -4.5833E-02 | 5.6703E-03 |
| 8 | 2.2363E-03 | -2.8434E-04 |
| 9 | 4.746E-05 | 7.2275E-07 |
| 10 | 1.6751E-05 | -9.3531E-07 |
| 11 | 4.2338E-06 | -1.7884E-07 |
| 12 | 2.3593E-07 | -3.6263E-09 |
| 13 | 1.9027E-08 | -2.5888E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.575 | mm | 0.0223 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.74 deg | 4.595 | mm | 0.0919 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 4.7576): coefficients match the patent table, but the chief
  ray at the printed half field lands at about 4.77 mm (or fails), not 4.595; probably the patent's
  data.
