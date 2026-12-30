# Miniature camera lens, 6 elements, 4.81 mm, f/2.25

- lens: US9063319B1/example-1
- source: US9063319B1
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.81
- f_number: 2.25
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.81 mm at f/2.25, with a half field of 38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.25 (focal length divided by entrance pupil diameter).
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.377 | air | stop |
| 2 | 1.739 | 0.571 | 1.544 / 55.9 | element 1, asphere |
| 3 | 12.479 | 0.088 | air | asphere |
| 4 | 6.063 | 0.25 | 1.640 / 23.3 | element 2, asphere |
| 5 | 2.549 | 0.376 | air | asphere |
| 6 | 9.732 | 0.526 | 1.544 / 55.9 | element 3, asphere |
| 7 | -21.981 | 0.591 | air | asphere |
| 8 | -3.462 | 0.3 | 1.640 / 23.3 | element 4, asphere |
| 9 | -3.704 | 0.033 | air | asphere |
| 10 | 4.260 | 0.389 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.931 | 0.376 | air | asphere |
| 12 | 4.360 | 0.958 | 1.535 / 55.7 | element 6, asphere |
| 13 | 2.081 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.33268 | -1.0713E-02 | 2.4708E-02 | -4.9234E-02 | 4.8851E-02 | -2.1055E-02 | 3.0175E-03 | 0 |
| 3 | -89.766 | -1.0027E-01 | 2.767E-01 | -4.3252E-01 | 4.3838E-01 | -2.4311E-01 | 5.2463E-02 | 0 |
| 4 | -63.991 | -1.7198E-01 | 4.2971E-01 | -6.3398E-01 | 6.2636E-01 | -3.5726E-01 | 8.1977E-02 | 0 |
| 5 | -23.334 | 2.9618E-02 | 1.0865E-01 | -2.2847E-01 | 3.3086E-01 | -2.3798E-01 | 6.8551E-02 | 0 |
| 6 | -90 | -2.9658E-02 | -4.989E-02 | 1.6187E-01 | -2.2919E-01 | 1.6656E-01 | -4.3715E-02 | 0 |
| 7 | -1E+00 | -5.1583E-02 | 7.3964E-02 | -2.1054E-01 | 3.0593E-01 | -2.4596E-01 | 1.0307E-01 | -1.6286E-02 |
| 8 | 1 | -1.1521E-02 | 4.9413E-02 | -7.0575E-02 | 2.703E-02 | -4.765E-03 | 0 | 0 |
| 9 | -8.324 | -5.1333E-02 | 6.9357E-02 | -6.8042E-02 | 2.4228E-02 | -2.7416E-03 | 0 | 0 |
| 10 | -68.947 | 5.0979E-02 | -8.6159E-02 | 4.8745E-02 | -2.6304E-02 | 7.1987E-03 | -6.7221E-04 | 0 |
| 11 | -30.724 | -3.1368E-03 | 9.5694E-05 | -1.0284E-02 | 4.1328E-03 | -5.9196E-04 | 2.8822E-05 | 0 |
| 12 | -2.3613 | -1.6739E-01 | 6.0303E-02 | -1.1751E-02 | 1.4612E-03 | -1.191E-04 | 5.9063E-06 | -1.3574E-07 |
| 13 | -1.0632E+00 | -1.2698E-01 | 4.3455E-02 | -1.1887E-02 | 2.1387E-03 | -2.3292E-04 | 1.3765E-05 | -3.3618E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.81 | mm | 0.0192 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Terms that a line break had cut in the text of the patent were added.
