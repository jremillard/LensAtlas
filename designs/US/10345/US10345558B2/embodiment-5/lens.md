# Miniature camera lens, 6 elements, 3.211 mm, f/2.2

- lens: US10345558B2/embodiment-5
- source: US10345558B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.211
- f_number: 2.2
- half_field_deg: 41.95
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.211 mm at f/2.2, with a
half field of 41.95 degrees.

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
- Half field: 41.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.174 | air | stop |
| 2 | 1.679 | 0.41 | 1.535 / 55.7 | element 1, asphere |
| 3 | -22.916 | 0.048 | air | asphere |
| 4 | 3.221 | 0.25 | 1.636 / 23.9 | element 2, asphere |
| 5 | 1.448 | 0.306 | air | asphere |
| 6 | -17.885 | 0.385 | 1.535 / 55.7 | element 3, asphere |
| 7 | -2.64 | 0.048 | air | asphere |
| 8 | -6.731 | 0.332 | 1.535 / 55.7 | element 4, asphere |
| 9 | -4.958 | 0.213 | air | asphere |
| 10 | -1.061 | 0.25 | 1.636 / 23.9 | element 5, asphere |
| 11 | -1.151 | 0.121 | air | asphere |
| 12 | 8.79 | 0.797 | 1.535 / 55.7 | element 6, asphere |
| 13 | 328.651 | 0.293 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.936 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.15149 | 1.2384E-02 | 2.4577E-02 | -3.1386E-02 | -4.0718E-03 | 8.321E-02 | -7.7781E-02 | 0 |
| 3 | 0 | -2.2611E-02 | 1.4984E-01 | -1.5299E-01 | 3.4042E-02 | 3.8219E-02 | -6.3801E-02 | 0 |
| 4 | -61.133 | -6.9441E-02 | 8.2065E-02 | 4.4531E-02 | -1.6987E-01 | 6.4949E-02 | 2.6394E-02 | 0 |
| 5 | -6.1833 | -4.329E-03 | 1.5151E-02 | 1.6837E-01 | -2.7944E-01 | 1.8407E-01 | -2.7388E-02 | 0 |
| 6 | 0 | -1.8032E-02 | -5.2994E-02 | -2.9807E-03 | 5.7973E-02 | -6.3453E-03 | -1.1773E-02 | 0 |
| 7 | -14.75 | -4.5566E-02 | -6.5716E-02 | 2.2167E-02 | 4.3606E-03 | 2.3187E-02 | 2.9117E-03 | 0 |
| 8 | 0 | -9.3227E-02 | -9.24E-02 | 6.6871E-02 | -4.833E-02 | 3.0068E-02 | 6.68E-02 | -4.4454E-02 |
| 9 | 7.2854 | -1.1419E-01 | -2.9728E-02 | 2.5369E-02 | 3.275E-02 | -1.0785E-02 | -7.6372E-04 | 2.4209E-04 |
| 10 | -4.3941 | -6.13E-02 | -6.2784E-03 | 1.0343E-01 | -4.9508E-02 | -1.2392E-03 | 4.865E-03 | -1.7179E-03 |
| 11 | -0.74411 | 1.2488E-01 | -4.2135E-02 | 2.9575E-02 | 9.7893E-03 | -4.5694E-03 | -3.7944E-03 | 1.1848E-03 |
| 12 | -58.846 | -1.5798E-01 | 9.3646E-02 | -6.5734E-02 | 3.8513E-02 | -1.223E-02 | 1.9049E-03 | -1.158E-04 |
| 13 | 0 | -6.8112E-02 | 2.8612E-02 | -1.3764E-02 | 4.4448E-03 | -9.0781E-04 | 1.0236E-04 | -4.4718E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2114 | mm | 0.0128 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric table was read again from the text of the patent in the second check: values of
  surfaces 8 to 13 were missing or had been read wrongly.
