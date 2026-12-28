# Miniature camera lens, 6 elements, 3.805 mm, f/2.1

- lens: US10409039B2/embodiment-2
- source: US10409039B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.805
- f_number: 2.1
- half_field_deg: 38.19
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.805 mm at f/2.1, with a half field of
38.19 degrees.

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
- Half field: 38.185 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.072 | 0.24 | 1.8211 / 24.06 | 1 in the patent, element 1, asphere |
| 3 | 1.541 | 0.047 | air | 2 in the patent, asphere |
| 4 | 1.442 | 0.638 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -15.864 | 0.623 | air | 4 in the patent, asphere |
| 6 | -4.263 | 0.493 | 1.9229 / 20.88 | 5 in the patent, element 3, asphere |
| 7 | -66.899 | 0.129 | air | 6 in the patent, asphere |
| 8 | -2.508 | 0.489 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.564 | 0.03 | air | 8 in the patent, asphere |
| 10 | 3.486 | 0.671 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -3.796 | 0.532 | air | 10 in the patent, asphere |
| 12 | -1.523 | 0.25 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 4.816 | 0.211 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -6.8062 | 9.9545E-03 | -3.3216E-02 | -3.1063E-02 | 3.2375E-02 | 2.2555E-02 | -7.0554E-02 | 3.8086E-02 |
| 3 | -5.4608 | -8.39E-03 | -1.9233E-02 | -6.6341E-02 | 8.4812E-02 | -5.1447E-02 | 8.1635E-03 | 7.1933E-03 |
| 4 | -4.3572 | 5.0969E-02 | 2.1366E-02 | -3.3977E-02 | 2.5634E-02 | -4.5259E-03 | 1.8089E-03 | -2.6575E-03 |
| 5 | 12.65 | -2.754E-02 | 7.8548E-03 | 1.9615E-02 | -4.4393E-02 | 3.6902E-02 | -1.806E-02 | 2.3772E-03 |
| 6 | 0.17742 | -1.8317E-01 | 1.2384E-03 | 4.4047E-02 | -7.6062E-02 | 1.3169E-02 | 7.3274E-02 | -4.2774E-02 |
| 7 | -158.54 | -1.553E-01 | 5.9799E-02 | -1.5481E-02 | 3.2644E-03 | 3.7094E-03 | -8.8451E-04 | 8.3737E-06 |
| 8 | 1.8064 | 4.4767E-02 | -8.9372E-03 | 2.0007E-02 | 1.0588E-03 | -2.3319E-03 | -4.1444E-04 | 3.9316E-04 |
| 9 | -2.5598 | -3.8631E-02 | 1.2801E-02 | 5.1673E-03 | -1.0995E-03 | 1.1972E-04 | 2.8201E-04 | -9.6178E-05 |
| 10 | -0.34859 | -4.6112E-02 | 1.8599E-03 | 1.2165E-03 | -2.2848E-04 | -6.7343E-05 | -1.4865E-06 | 4.4874E-07 |
| 11 | 0.1388 | 6.6169E-03 | 4.6877E-03 | -1.2164E-04 | -1.4817E-04 | -3.7077E-05 | -1.4564E-06 | 1.3972E-06 |
| 12 | -2.672 | -2.4275E-02 | 6.2029E-03 | 5.9153E-04 | -9.5983E-05 | -1.2754E-05 | -1.3948E-06 | 5.4043E-07 |
| 13 | -0.56913 | -2.7619E-02 | 2.3272E-03 | -3.75E-05 | -9.8058E-06 | -3.1092E-06 | 9.1304E-09 | 4.1169E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.805 | mm | 0.0152 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.185 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
