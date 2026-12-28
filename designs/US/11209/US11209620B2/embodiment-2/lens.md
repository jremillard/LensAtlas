# Miniature camera lens, 6 elements, 3.402 mm, f/2

- lens: US11209620B2/embodiment-2
- source: US11209620B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.402
- f_number: 2
- half_field_deg: 41.12
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.402 mm at f/2, with a half field of
41.12 degrees.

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
- Half field: 41.115 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.789 | 0.215 | 1.9229 / 18.9 | 1 in the patent, element 1, asphere |
| 3 | 1.439 | 0.035 | air | 2 in the patent, asphere |
| 4 | 1.516 | 0.462 | 1.741 / 52.64 | 3 in the patent, element 2, asphere |
| 5 | 4.486 | 0.177 | air | 4 in the patent, asphere |
| 6 | 3.446 | 0.219 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 3.403 | 0.225 | air | 6 in the patent, asphere |
| 8 | -6.548 | 0.521 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -2.286 | 0.244 | air | 8 in the patent, asphere |
| 10 | -0.883 | 0.346 | 1.6613 / 20.37 | 9 in the patent, element 5, asphere |
| 11 | -1.309 | 0.035 | air | 10 in the patent, asphere |
| 12 | 1.42 | 0.91 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.34 | 0.836 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.50393 | -1.1125E-01 | -1.197E-04 | -3.1791E-02 | -1.1365E-02 | -4.1632E-02 | 7.4732E-02 | -2.4748E-02 |
| 3 | -3.8809 | -1.6231E-01 | 1.6927E-01 | -1.0352E-01 | -2.8535E-01 | 1.3093E-01 | 3.6942E-01 | -2.6618E-01 |
| 4 | 0.97019 | -2.2815E-01 | 3.1207E-01 | -1.8453E-01 | -1.7462E-01 | 1.0855E-01 | 1.8468E-01 | -1.624E-01 |
| 5 | -28.757 | -4.014E-02 | 4.5539E-02 | 5.8245E-02 | -3.2012E-02 | -6.4801E-02 | -9.13E-02 | 9.3121E-02 |
| 6 | -8.7996 | -2.1248E-01 | -3.0596E-02 | -4.6194E-02 | 1.2698E-01 | 4.9998E-02 | -1.8593E-01 | 1.0121E-01 |
| 7 | -4.552 | -1.0035E-01 | -3.9183E-02 | 1.1664E-01 | 8.4152E-02 | -3.992E-02 | -6.4078E-02 | 6.5364E-02 |
| 8 | 0 | -9.0635E-02 | 5.3694E-02 | 2.7621E-02 | 4.2382E-02 | 1.6477E-02 | -6.7719E-02 | 1.0794E-03 |
| 9 | 2.4093 | -6.7786E-02 | 5.1064E-02 | 2.5475E-02 | 9.0023E-03 | 5.2514E-03 | 2.7544E-03 | -7.5428E-03 |
| 10 | -5.0432 | -7.9476E-02 | 1.2145E-02 | -8.9327E-03 | 6.0387E-04 | 2.7884E-03 | -1.5861E-04 | -3.0612E-04 |
| 11 | -3.7335 | 9.8247E-03 | -2.3057E-02 | 3.3338E-03 | 1.4114E-03 | 3.5869E-04 | 1.4399E-04 | -8.5483E-05 |
| 12 | -9.695 | -9.3259E-02 | 1.708E-02 | -7.1648E-06 | -1.1123E-04 | 4.3628E-07 | -4.2986E-06 | 6.2563E-07 |
| 13 | -5.5718 | -4.3942E-02 | 8.5026E-03 | -1.2722E-03 | 6.8894E-05 | -1.6943E-06 | 1.928E-07 | 3.7769E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.402 | mm | 0.0136 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.115 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
