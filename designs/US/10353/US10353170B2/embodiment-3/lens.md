# Miniature camera lens, 6 elements, 4.342 mm, f/2.2

- lens: US10353170B2/embodiment-3
- source: US10353170B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.342
- f_number: 2.2
- half_field_deg: 41.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.342 mm at f/2.2, with a half field of
41.9 degrees.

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
- Half field: 41.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 2.046 | 0.476 | 1.741 / 52.64 | 1 in the patent, element 1, asphere |
| 3 | 6.969 | 0.053 | air | 2 in the patent, asphere |
| 4 | 7.45 | 0.285 | 1.6448 / 22.44 | 3 in the patent, element 2, asphere |
| 5 | 3.226 | 0.377 | air | 4 in the patent, asphere |
| 6 | -14.935 | 0.614 | 1.741 / 52.64 | 5 in the patent, element 3, asphere |
| 7 | -4.419 | 0.382 | air | 6 in the patent, asphere |
| 8 | -3.895 | 0.328 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | -10.336 | 0.421 | air | 8 in the patent, asphere |
| 10 | 3.197 | 0.567 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -30.097 | 0.751 | air | 10 in the patent, asphere |
| 12 | -1.508 | 0.25 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | -8.682 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.14 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.74996 | -2.9355E-03 | -6.0586E-03 | -2.4853E-02 | -4.0026E-03 | -6.0216E-03 | 1.2116E-02 | -8.4013E-03 |
| 3 | 2.2335 | -1.3444E-01 | 8.4159E-02 | -3.2081E-02 | -2.7587E-02 | 1.1904E-02 | 4.0215E-03 | -4.4498E-03 |
| 4 | 32.579 | -1.4926E-01 | 1.9572E-01 | -5.6193E-02 | -2.6119E-02 | 1.2025E-02 | 1.4589E-02 | -1.1598E-02 |
| 5 | 5.9174 | -2.2709E-02 | 6.9227E-02 | -2.7818E-02 | 1.7501E-02 | -3.5935E-02 | 4.1439E-02 | -1.6223E-02 |
| 6 | 0 | -5.2545E-02 | -1.6755E-02 | -8.6368E-03 | -9.1819E-03 | 3.5768E-02 | -2.065E-02 | 1.545E-02 |
| 7 | -22.205 | -6.441E-02 | -1.5864E-02 | 9.9503E-03 | 6.9496E-03 | -1.2779E-02 | 9.2522E-03 | -1.2574E-03 |
| 8 | -39.484 | -1.2495E-01 | 7.4745E-02 | -1.3192E-02 | -4.5398E-04 | 2.2691E-03 | -1.2948E-03 | 1.3933E-04 |
| 9 | -116.42 | -1.145E-01 | 5.9502E-02 | -1.5754E-03 | -2.1889E-03 | -3.241E-04 | 1.1525E-04 | -1.226E-07 |
| 10 | -3.0421 | -6.7964E-02 | 1.5065E-03 | 1.5665E-03 | -1.5163E-03 | 6.708E-04 | -1.6538E-04 | 1.005E-05 |
| 11 | 0 | 1.5763E-02 | -2.715E-02 | 8.9299E-03 | -1.5734E-03 | 1.635E-04 | -1.6872E-05 | 1.177E-06 |
| 12 | -1.7661 | 2.1966E-02 | -1.574E-02 | 5.8145E-03 | -9.9037E-04 | 8.9666E-05 | -4.2272E-06 | 8.4067E-08 |
| 13 | -8.3853 | 4.6013E-03 | -8.2789E-03 | 2.6551E-03 | -5.1152E-04 | 5.2737E-05 | -2.6532E-06 | 5.9957E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.342 | mm | 0.0174 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.9 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
