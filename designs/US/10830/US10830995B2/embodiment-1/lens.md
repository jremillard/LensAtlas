# Miniature camera lens, 6 elements, 3.817 mm, f/2.1

- lens: US10830995B2/embodiment-1
- source: US10830995B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.817
- f_number: 2.1
- half_field_deg: 37.94
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.817 mm at f/2.1, with a half field of
37.94 degrees.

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
- Half field: 37.935 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop in the patent, stop |
| 2 | 2.1069 | 0.23 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.5829 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.6549 | 0.613 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -14.1455 | 0.623 | air | 4 in the patent, asphere |
| 6 | -6.7702 | 0.3 | 1.7225 / 29.23 | 5 in the patent, element 3, asphere |
| 7 | 36.848 | 0.204 | air | 6 in the patent, asphere |
| 8 | -2.5943 | 0.655 | 1.5449 / 55.93 | 7 in the patent, element 4, asphere |
| 9 | -1.6664 | 0.03 | air | 8 in the patent, asphere |
| 10 | 3.6257 | 0.499 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -9.3083 | 0.711 | air | 10 in the patent, asphere |
| 12 | -1.7098 | 0.229 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 4.7547 | 0.14 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.2859 | -4.6739E-02 | -5.7521E-03 | -3.7754E-03 | -1.1997E-01 | 2.459E-01 | -2.0517E-01 | 6.4668E-02 |
| 3 | -2.8121 | -1.1684E-02 | 1.6564E-02 | -2.3235E-01 | 3.8395E-01 | -3.5963E-01 | 1.8014E-01 | -3.5358E-02 |
| 4 | -4.3427 | 1.0237E-01 | 6.3816E-03 | -1.2275E-01 | 1.7617E-01 | -7.0255E-02 | -1.71E-02 | 1.3981E-02 |
| 5 | -14.58 | -3.33E-02 | -1.009E-04 | 9.3076E-02 | -2.0321E-01 | 3.1903E-01 | -2.4458E-01 | 6.6546E-02 |
| 6 | 29.897 | -2.0257E-01 | -1.1395E-02 | 8.0111E-02 | -3.1368E-02 | -2.1394E-02 | 3.3842E-02 | -2.2276E-02 |
| 7 | 100.21 | -1.3529E-01 | 1.8896E-02 | 2.0706E-02 | 3.0133E-03 | 5.5876E-04 | -4.7989E-03 | 1.8027E-03 |
| 8 | 2.644 | 1.13E-01 | -6.5424E-02 | 1.3411E-02 | 9.2159E-03 | -7.7795E-04 | -2.8028E-03 | 1.6947E-03 |
| 9 | -3.6523 | -8.7875E-02 | 2.336E-02 | -4.4853E-03 | -2.3399E-03 | -7.6611E-04 | 4.3213E-05 | 2.8132E-04 |
| 10 | 0.90917 | -5.8181E-02 | 6.2167E-03 | -3.5551E-03 | -7.6797E-04 | 1.5893E-04 | 8.1382E-05 | -1.3612E-05 |
| 11 | 21.528 | 6.863E-03 | -1.0278E-02 | 2.5951E-04 | 2.3886E-04 | 4.0316E-05 | 5.341E-06 | -6.7887E-07 |
| 12 | -2.5914 | -4.7619E-02 | 8.3659E-03 | 1.2824E-03 | -1.0132E-04 | -3.7612E-05 | -4.5513E-06 | 1.1468E-06 |
| 13 | -0.33706 | -5.5743E-02 | 1.3957E-02 | -1.9074E-03 | 3.3319E-05 | 9.0966E-06 | 5.0381E-07 | -1.2573E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.817 | mm | 0.0153 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.935 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
