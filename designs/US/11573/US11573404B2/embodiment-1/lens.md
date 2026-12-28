# Miniature camera lens, 6 elements, 5.477 mm, f/1.9

- lens: US11573404B2/embodiment-1
- source: US11573404B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.477
- f_number: 1.9
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 5.477 mm at f/1.9, with a half field of
39.3 degrees.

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
- Half field: 39.305 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.598 | air | stop in the patent, stop |
| 2 | 1.936 | 0.885 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 7.737 | 0.104 | air | 2 in the patent, asphere |
| 4 | 5.669 | 0.25 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 3.239 | 0.458 | air | 4 in the patent, asphere |
| 6 | 17.287 | 0.4 | 1.6153 / 25.94 | 5 in the patent, element 3, asphere |
| 7 | 14.285 | 0.157 | air | 6 in the patent, asphere |
| 8 | -49.797 | 0.4 | 1.6359 / 23.82 | 7 in the patent, element 4, asphere |
| 9 | -46.351 | 0.281 | air | 8 in the patent, asphere |
| 10 | -19.484 | 0.799 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -4.452 | 0.598 | air | 10 in the patent, asphere |
| 12 | 4.231 | 0.929 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 1.787 | 0.6 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 | 13 in the patent |
| 15 | infinity | 0.396 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.79253 | 5.8493E-03 | 5.0971E-02 | -1.2919E-01 | 1.9592E-01 | -1.8109E-01 | 1.0456E-01 | -3.7101E-02 |
| 3 | 0 | -7.0582E-02 | 1.3747E-01 | -2.5912E-01 | 3.7999E-01 | -3.7722E-01 | 2.3979E-01 | -9.321E-02 |
| 4 | 0 | -9.3932E-02 | 1.707E-01 | -2.7812E-01 | 4.576E-01 | -5.3934E-01 | 4.0755E-01 | -1.8648E-01 |
| 5 | 0 | -4.312E-02 | 1.3121E-01 | -2.9745E-01 | 6.7424E-01 | -9.6965E-01 | 8.68E-01 | -4.7738E-01 |
| 6 | 0 | -7.5177E-02 | 1.0675E-01 | -3.0858E-01 | 5.9158E-01 | -7.4681E-01 | 5.9707E-01 | -2.8699E-01 |
| 7 | 0 | -1.1736E-01 | 1.3122E-01 | -2.858E-01 | 4.1088E-01 | -3.7731E-01 | 2.1665E-01 | -6.9046E-02 |
| 8 | 0 | -1.284E-01 | 1.4038E-01 | -2.5325E-01 | 3.3459E-01 | -2.8739E-01 | 1.7027E-01 | -6.5761E-02 |
| 9 | 0 | -9.2148E-02 | 1.1766E-01 | -1.5723E-01 | 1.4938E-01 | -8.8852E-02 | 3.373E-02 | -8.056E-03 |
| 10 | 0 | -5.5192E-02 | 8.7555E-02 | -9.725E-02 | 6.5468E-02 | -2.9251E-02 | 8.8443E-03 | -1.7183E-03 |
| 11 | 0 | -5.3647E-02 | 6.6256E-02 | -4.1374E-02 | 1.5785E-02 | -4.1341E-03 | 8.0847E-04 | -1.1661E-04 |
| 12 | 0 | -1.5013E-01 | 7.5675E-02 | -2.8939E-02 | 7.498E-03 | -1.2581E-03 | 1.3455E-04 | -8.8602E-06 |
| 13 | -6.336 | -3.9109E-02 | 1.3852E-02 | -3.6246E-03 | 6.4296E-04 | -7.8192E-05 | 6.401E-06 | -3.3537E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 7.4587E-03 | -6.6087E-04 |
| 3 | 2.0132E-02 | -1.8571E-03 |
| 4 | 4.7238E-02 | -5.1272E-03 |
| 5 | 1.5328E-01 | -2.2409E-02 |
| 6 | 7.5834E-02 | -8.3589E-03 |
| 7 | 9.6681E-03 | -2.0305E-04 |
| 8 | 1.4423E-02 | -1.3432E-03 |
| 9 | 1.1037E-03 | -6.597E-05 |
| 10 | 1.9126E-04 | -9.2034E-06 |
| 11 | 1.0715E-05 | -4.4584E-07 |
| 12 | 3.2766E-07 | -5.2129E-09 |
| 13 | 1.0101E-08 | -1.3229E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.477 | mm | 0.0219 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.305 deg | 4.595 | mm | 0.0919 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 4.78512): coefficients match the patent table, but the chief
  ray at the printed half field lands at about 4.77 mm (or fails), not 4.595; probably the patent's
  data.
