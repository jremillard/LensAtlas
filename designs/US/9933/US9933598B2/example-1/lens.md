# Wide-angle lens, 6 elements, 3.15 mm, f/2.3

- lens: US9933598B2/example-1
- source: US9933598B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.15
- f_number: 2.3
- half_field_deg: 59.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements and 5 aspheric surfaces. The focal length is 3.15 mm at f/2.3, with a half field of
59.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.4989 | 1.02 | 1.58913 / 61.13 | element 1 |
| 2 | 3.8397 | 2.183 | air |  |
| 3 | -6.6801 | 0.7505 | 1.53112 / 55.3 | element 2, asphere |
| 4 | -403.5513 | 0.9137 | air | asphere |
| 5 | -32.8213 | 2.8524 | 1.6968 / 55.53 | element 3 |
| 6 | -6.0304 | 1.4 | air |  |
| 7 | infinity | 2.6141 | air | stop |
| 8 | 10.8703 | 1.2 | 1.53112 / 55.3 | element 4, asphere |
| 9 | -4.3607 | 0.2 | air | asphere |
| 10 | 37.3079 | 2.2435 | 1.6779 / 55.34 | element 5 |
| 11 | -3.7589 | 0.135 | air |  |
| 12 | -3.1729 | 1 | 1.63367 / 23.82 | element 6, asphere |
| 13 | 25.0019 | 3.6983 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 1.6333077 | -1.3752455E-18 | 2.0651146E-02 | -3.9873133E-03 | -8.0026612E-05 | -7.8498773E-05 | 3.1982832E-05 | 1.9813944E-05 |
| 4 | -4.1281526 | -2.9226644E-17 | 1.431552E-02 | 1.0045646E-02 | -7.5491506E-03 | 8.9684228E-04 | 5.812462E-04 | -5.182196E-05 |
| 8 | 2.6619142 | -5.4300948E-18 | -4.7573916E-03 | 1.0781272E-02 | -4.1072455E-03 | -8.1620684E-03 | 7.1462927E-03 | 7.350448E-04 |
| 9 | 0.1502689 | -3.6087793E-18 | 7.364474E-03 | -3.4229822E-03 | 8.819579E-04 | 6.5515226E-04 | -2.6021296E-04 | -1.7200715E-05 |
| 12 | -0.61148668 | -5.6662176E-19 | -4.4634429E-05 | 2.8625802E-03 | -1.1365009E-03 | -7.1702264E-04 | 3.8700337E-04 | 8.8942297E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -5.9470159E-06 | -9.3369882E-07 | 3.5036862E-07 | 2.105403E-08 | -9.9928964E-09 | -1.6341649E-10 | 1.1610788E-10 |
| 4 | -5.8402135E-05 | -7.168465E-08 | 5.4423458E-06 | -2.6591387E-07 | -2.749145E-07 | 8.9496614E-09 | 8.0782936E-09 |
| 8 | -2.1463516E-03 | 1.7379031E-04 | 3.0321887E-04 | -4.2999248E-05 | -1.9105442E-05 | 2.8867004E-06 | 1.7154804E-07 |
| 9 | 2.0104655E-05 | -9.4543994E-07 | -1.2042158E-07 | -3.8539461E-08 | -6.3919014E-08 | 4.2315332E-09 | 2.4376563E-09 |
| 12 | -6.8159137E-05 | -5.0995989E-06 | 5.5486622E-06 | 1.2880219E-07 | -1.9460092E-07 | 5.194663E-12 | 2.3273169E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.15 | mm | 0.0126 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
