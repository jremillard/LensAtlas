# Miniature camera lens, 6 elements, 5.89 mm, f/2.4

- lens: US12313907B2/example-2
- source: US12313907B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.89
- f_number: 2.4
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS Co., Ltd. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 5.89 mm at f/2.4, with a half field of 26
degrees.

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
- Half field: 26.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6441 | air | stop |
| 2 | 1.4826 | 0.906 | 1.544 / 55.86 | element 1, asphere |
| 3 | 8.2502 | 0.0975 | air | asphere |
| 4 | 5.0511 | 0.24 | 1.671 / 19.48 | element 2, asphere |
| 5 | 2.2029 | 0.3625 | air | asphere |
| 6 | 7.5813 | 0.27 | 1.535 / 55.66 | element 3, asphere |
| 7 | 4.7183 | 0.4571 | air | asphere |
| 8 | 4.6647 | 0.2439 | 1.671 / 19.48 | element 4, asphere |
| 9 | 5.5819 | 0.9989 | air | asphere |
| 10 | -14.4325 | 0.335 | 1.544 / 55.86 | element 5, asphere |
| 11 | 4.4764 | 0.09 | air | asphere |
| 12 | infinity | 0.5792 | 1.671 / 19.48 | element 6, asphere |
| 13 | -13.4677 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.4062 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.11072E-03 | -2.216007E-03 | 8.43512E-03 | -7.032401E-03 | 2.819075E-03 | 0 | 0 |
| 3 | 0 | -1.001271E-01 | 2.631724E-01 | -2.421637E-01 | 1.137997E-01 | -2.398434E-02 | 0 | 0 |
| 4 | 0 | -3.039921E-01 | 8.367468E-01 | -1.18276E+00 | 1.222957E+00 | -9.112932E-01 | 4.170472E-01 | -8.567484E-02 |
| 5 | 0 | -2.949919E-01 | 9.040029E-01 | -1.299532E+00 | 1.14836E+00 | 3.991679E-01 | -1.725056E+00 | 1.091362E+00 |
| 6 | 0 | -2.304971E-01 | 1.974684E-01 | 1.112546E+00 | -3.415441E+00 | 4.972776E+00 | -3.81128E+00 | 1.230987E+00 |
| 7 | 0 | -2.258548E-01 | 5.032405E-01 | -3.833125E-01 | 3.827207E-01 | -4.116873E-01 | 1.908181E-01 | 0 |
| 8 | 0 | -2.545218E-01 | 2.604819E-01 | -3.137354E-01 | 4.2344E-01 | -3.358249E-01 | 1.222738E-01 | -1.591767E-02 |
| 9 | 0 | -2.114849E-01 | 2.161776E-01 | -2.700568E-01 | 3.353596E-01 | -2.406263E-01 | 8.416752E-02 | -1.144347E-02 |
| 10 | 0 | -1.542949E-01 | 5.143679E-02 | -2.766835E-02 | 2.132583E-02 | -7.772461E-03 | 1.309079E-03 | -8.516965E-05 |
| 11 | 0 | -1.51232E-01 | 5.5138E-02 | -1.873784E-02 | 4.660879E-03 | -7.175402E-04 | 5.311128E-05 | 0 |
| 12 | 0 | -6.461189E-02 | 3.433126E-02 | -1.308644E-02 | 2.484394E-03 | -1.172697E-04 | -1.695146E-05 | 1.359126E-06 |
| 13 | 0 | -5.967387E-02 | 3.188756E-02 | -1.344467E-02 | 3.833021E-03 | -7.36714E-04 | 8.789036E-05 | -4.628244E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.89 | mm | 0.0236 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 26.0 deg | 2.91 | mm | 0.0582 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
