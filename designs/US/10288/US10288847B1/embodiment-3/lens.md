# Miniature camera lens, 6 elements, 3.822 mm, f/2.1

- lens: US10288847B1/embodiment-3
- source: US10288847B1
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.822
- f_number: 2.1
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.822 mm at f/2.1, with a half field of
38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop in the patent, stop |
| 2 | 1.9346 | 0.23 | 1.9229 / 18.9 | 1 in the patent, element 1, asphere |
| 3 | 1.4537 | 0.044 | air | 2 in the patent, asphere |
| 4 | 1.4925 | 0.624 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -11.5844 | 0.37 | air | 4 in the patent, asphere |
| 6 | 18.4909 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 7.8351 | 0.454 | air | 6 in the patent, asphere |
| 8 | -1.0939 | 0.315 | 1.5449 / 55.93 | 7 in the patent, element 4, asphere |
| 9 | -1.2349 | 0.03 | air | 8 in the patent, asphere |
| 10 | 2.9004 | 0.781 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -5.1846 | 0.444 | air | 10 in the patent, asphere |
| 12 | -2.816 | 0.4 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 2.5144 | 0.202 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -7.4317 | -2.1568E-03 | -2.2487E-02 | -4.4114E-02 | -8.2482E-02 | 2.214E-01 | -1.8496E-01 | 5.2846E-02 |
| 3 | -7.9935 | 1.0541E-02 | 3.8895E-02 | -3.1476E-01 | 3.8313E-01 | -2.9922E-01 | 1.8179E-01 | -6.0455E-02 |
| 4 | -9.5364 | 1.1053E-01 | 2.3242E-02 | -1.1153E-01 | 1.1771E-01 | -6.2656E-02 | 3.2329E-02 | -5.7502E-03 |
| 5 | 119.5 | -6.521E-02 | 4.6753E-02 | 8.2532E-03 | -4.2321E-02 | 2.6531E-01 | -3.8344E-01 | 1.896E-01 |
| 6 | 19.324 | -2.7531E-01 | -5.0918E-02 | 1.0936E-01 | -2.8999E-02 | 5.6677E-02 | 4.1862E-02 | -4.3082E-02 |
| 7 | -19.4 | -1.8992E-01 | -2.4782E-02 | 3.2929E-02 | 3.4673E-02 | -2.8187E-03 | -6.9682E-03 | 1.4478E-02 |
| 8 | -0.40486 | 3.3662E-01 | -2.1459E-01 | 4.402E-02 | 1.5147E-02 | 8.7558E-03 | -6.8142E-03 | 2.6365E-03 |
| 9 | -3.021 | -2.3901E-03 | -4.8814E-03 | 9.9452E-03 | -2.034E-04 | 4.4852E-04 | 9.9325E-04 | -1.0699E-03 |
| 10 | -0.017959 | -9.1141E-02 | 3.063E-02 | -1.2511E-02 | 2.3339E-03 | -5.9258E-05 | -9.9044E-07 | -1.2949E-05 |
| 11 | 4.7441 | 5.0483E-03 | -2.2662E-02 | 3.7486E-03 | 2.6499E-04 | 1.5468E-05 | 7.8553E-06 | 5.2725E-06 |
| 12 | 0.049631 | -7.9252E-02 | 1.2008E-02 | 1.1251E-03 | -3.8561E-05 | 5.1699E-05 | 6.3251E-06 | -4.4757E-07 |
| 13 | -14.721 | -5.2403E-02 | 1.404E-02 | -1.8157E-03 | 4.4905E-05 | 1.439E-06 | 1.4638E-06 | -1.6554E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.822 | mm | 0.0153 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.2 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
