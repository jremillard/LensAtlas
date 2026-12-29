# Miniature camera lens, 5 elements, 3.33 mm

- lens: US9170403B2/example-8
- source: US9170403B2
- example: Example 8, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- f_number: 2.2
- half_field_deg: 41.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.33 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.149 | air | stop |
| 2 | 1.44626 | 0.43 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 9.09917 | 0.062 | air | asphere |
| 4 | 10.50156 | 0.16 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 3.18152 | 0.367 | air | asphere |
| 6 | 4.81323 | 0.309 | 1.54488 / 54.87 | element 3, asphere |
| 7 | 20.39618 | 0.391 | air | asphere |
| 8 | 107.79569 | 0.578 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -2.42546 | 0.634 | air | asphere |
| 10 | -1.65327 | 0.612 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 6.8489 | 0.15 | air | asphere |
| 12 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.156 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.940997 | -8.81017E-02 | 2.1588E-01 | 5.10344E+00 | -4.78642E+01 | 2.01713E+02 | -4.78975E+02 | 6.81175E+02 |
| 3 | -2335.67 | -2.532E-01 | 3.32268E+00 | -2.44761E+01 | 1.03414E+02 | -2.7499E+02 | 4.37917E+02 | -3.28475E+02 |
| 4 | -3393.98 | -1.63795E-01 | 2.10354E+00 | -1.59846E+01 | 6.00963E+01 | -1.29109E+02 | 1.65326E+02 | -1.58836E+02 |
| 5 | -0.9056955 | 1.07554E-01 | -1.45344E+00 | 8.32648E+00 | -3.17066E+01 | 7.513E+01 | -9.47717E+01 | 6.34434E+01 |
| 6 | 8.29015 | 1.6827E-01 | -9.44711E-01 | 1.46948E-01 | 8.13773E+00 | -2.65212E+01 | 3.42236E+01 | -6.98426E+00 |
| 7 | 366.326 | 5.49083E-01 | -5.58939E+00 | 2.70361E+01 | -7.58354E+01 | 1.13708E+02 | -6.71109E+01 | -2.48665E+00 |
| 8 | 8522.85 | 2.36498E-01 | -2.06007E+00 | 9.08512E+00 | -2.412E+01 | 3.38552E+01 | -1.47423E+01 | -1.87561E+01 |
| 9 | -19.2308 | -2.80269E-01 | 1.18996E+00 | -3.27287E+00 | 3.95693E+00 | -1.47711E+00 | -7.38248E-01 | 6.97334E-02 |
| 10 | -0.136915 | 3.02121E-01 | -1.08574E+00 | 8.06218E-01 | 9.1108E-01 | -1.82384E+00 | 6.29994E-01 | 1.46443E-01 |
| 11 | 6.45503 | 7.07339E-01 | -2.39664E+00 | 3.92092E+00 | -4.024E+00 | 2.54401E+00 | -8.13902E-01 | -2.04465E-02 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | -7.38152E+02 | 1.27084E+03 | -2.65405E+03 | 3.5309E+03 | -2.56044E+03 | 8.78743E+02 | -8.85094E+01 |
| 3 | -8.24159E+00 | -4.88241E+01 | 6.09161E+02 | -7.16039E+02 | 1.09272E+02 | 2.55483E+02 | -1.17518E+02 |
| 4 | 3.17996E+02 | -6.77327E+02 | 4.55783E+02 | 8.32175E+02 | -1.84652E+03 | 1.35931E+03 | -3.64929E+02 |
| 5 | -6.78425E+01 | 1.00562E+02 | 4.81186E+01 | -2.96524E+02 | 2.86922E+02 | -8.98052E+01 | -4.38958E-01 |
| 6 | -3.11075E+01 | 3.76649E+01 | -1.7148E+01 | -1.46146E+01 | 4.38797E+01 | -3.95384E+01 | 1.24043E+01 |
| 7 | -1.0374E+02 | 3.0271E+02 | -2.08672E+02 | -1.51829E+02 | 3.11798E+02 | -1.75363E+02 | 3.45475E+01 |
| 8 | 1.38743E+01 | 2.08066E+01 | -1.59062E+01 | -2.43986E+01 | 3.62527E+01 | -1.70035E+01 | 2.73755E+00 |
| 9 | 2.59104E-01 | 6.50596E-01 | -2.16192E-01 | -7.67543E-01 | 6.78478E-01 | -2.03553E-01 | 2.00769E-02 |
| 10 | 6.48103E-01 | -8.06905E-01 | -1.13981E-02 | 4.24796E-01 | -2.71714E-01 | 7.79054E-02 | -9.38427E-03 |
| 11 | 7.9833E-02 | 1.47092E-02 | -2.26058E-02 | 2.58484E-03 | 2.41889E-03 | -8.65527E-04 | 8.71412E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | TABLE-US-00015 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.4 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants,
  aspheric terms.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
