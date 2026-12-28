# Miniature camera lens, 6 elements, 3.993 mm, f/2.2

- lens: US10495853B2/embodiment-3
- source: US10495853B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.993
- f_number: 2.2
- half_field_deg: 44.33
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Ptd. Ltd. from the patent "Camera Optical Lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.993 mm at f/2.2, with a half field of
44.33 degrees.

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
- Half field: 44.33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop in the patent, stop |
| 2 | 2.329 | 0.349 | 1.603 / 65.44 | 1 in the patent, element 1, asphere |
| 3 | 6.155 | 0.086 | air | 2 in the patent, asphere |
| 4 | 2.617 | 0.23 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 2.37 | 0.385 | air | 4 in the patent, asphere |
| 6 | -17.876 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 9.739 | 0.05 | air | 6 in the patent, asphere |
| 8 | 10.778 | 0.714 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -5.069 | 0.593 | air | 8 in the patent, asphere |
| 10 | 8.457 | 0.582 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.153 | 0.788 | air | 10 in the patent, asphere |
| 12 | -2.012 | 0.31 | 1.7292 / 54.68 | 11 in the patent, element 6, asphere |
| 13 | 6.915 | 0.177 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.98835 | 2.2998E-02 | 3.2536E-03 | 1.1743E-02 | 2.3586E-03 | -1.549E-03 | 6.2841E-03 | 0 |
| 3 | -120 | 3.3559E-02 | -2.2929E-02 | 3.87E-02 | 3.538E-02 | -2.643E-02 | -6.0159E-02 | 5.7717E-02 |
| 4 | 0.37239 | -9.0522E-02 | 3.6619E-02 | 1.6302E-02 | -1.7131E-02 | -1.0437E-02 | 2.7392E-03 | -2.2713E-03 |
| 5 | 0 | -6.7853E-02 | -5.7337E-03 | 1.2945E-02 | -3.611E-03 | -1.5347E-02 | -3.9928E-04 | -2.465E-03 |
| 6 | 0 | -8.865E-02 | -2.2057E-02 | -5.8615E-04 | -1.0654E-02 | -7.1986E-03 | 1.1272E-03 | 6.5124E-03 |
| 7 | 55.339 | -9.4597E-02 | 2.8439E-02 | 6.8278E-03 | -1.2061E-02 | 6.6522E-03 | -1.6669E-03 | 0 |
| 8 | 31.853 | -8.192E-02 | 4.4839E-02 | -5.4975E-03 | -1.4797E-03 | 5.6511E-04 | -2.8281E-04 | 2.9143E-05 |
| 9 | 2.7058 | -7.2638E-02 | 5.2766E-04 | -4.1095E-03 | 3.3601E-03 | -1.7593E-03 | 8.3231E-05 | 3.6312E-04 |
| 10 | 10 | -4.3673E-02 | 9.5751E-03 | -4.5505E-03 | 2.9887E-04 | -1.0319E-05 | 6.5077E-07 | 1.4244E-06 |
| 11 | -0.79799 | 3.2262E-02 | 5.715E-03 | -2.1291E-03 | 2.3097E-04 | -5.795E-06 | -5.26E-07 | 1.671E-08 |
| 12 | -4.5982 | -3.2067E-02 | 6.7306E-03 | 1.032E-04 | -7.1162E-05 | -5.6182E-06 | 1.4174E-06 | -5.8035E-08 |
| 13 | 3.5058 | -3.2015E-02 | 3.4879E-03 | -2.6087E-04 | 8.1835E-06 | -4.3593E-06 | 7.7419E-07 | -3.9129E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.993 | mm | 0.016 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.33 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
