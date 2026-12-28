# Telephoto lens, 6 elements, 13.82 mm, f/3.4

- lens: US11262545B2/embodiment-3
- source: US11262545B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.82
- f_number: 3.4
- half_field_deg: 10
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 13.82 mm at f/3.4, with a half field of 10 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.69 | air |  |
| 2 | 4.002 | 2.1 | 1.544 / 56 | element 1, asphere |
| 3 | -109.611 | 0.11 | air | asphere |
| 4 | 8.373 | 0.35 | 1.566 / 37.4 | element 2, asphere |
| 5 | 3.021 | 0.127 | air | asphere |
| 6 | 6.112 | 0.672 | 1.544 / 56 | element 3, asphere |
| 7 | -5.804 | -0.077 | air | asphere |
| 8 | infinity | 0.163 | air | stop |
| 9 | -7.861 | 1.668 | 1.559 / 40.4 | element 4, asphere |
| 10 | 6.425 | 0.376 | air | asphere |
| 11 | -3.546 | 0.788 | 1.705 / 14 | element 5, asphere |
| 12 | -3.917 | 0.222 | air | asphere |
| 13 | 96.866 | 0.3 | 1.614 / 26 | element 6, asphere |
| 14 | 25.244 | 0.64 | air | asphere |
| 15 | infinity | 5 | 1.517 / 64.2 |  |
| 16 | infinity | 2.618 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.2195 | 3.0067E-04 | -1.8367E-04 | 4.9942E-05 | -7.542E-06 | 4.8448E-07 | 0 | 0 |
| 3 | -90 | 1.5786E-02 | -3.1323E-03 | 1.3846E-03 | -4.179E-04 | 7.1498E-05 | 0 | 0 |
| 4 | 14.35 | -4.0092E-02 | 1.8872E-02 | -7.7143E-03 | 1.7157E-03 | -1.6139E-04 | 0 | 0 |
| 5 | 1.1426 | -5.9417E-02 | 3.1201E-02 | -1.2559E-02 | 3.4903E-03 | -4.0377E-04 | 0 | 0 |
| 6 | 0 | 5.3768E-03 | 8.6495E-04 | 2.8222E-04 | 2.3125E-04 | -4.9632E-05 | 0 | 0 |
| 7 | 0 | -6.3668E-05 | 1.17E-03 | 6.4537E-04 | -3.463E-04 | 4.6847E-05 | 0 | 0 |
| 9 | -1 | -1.1009E-02 | 8.4339E-03 | -1.2494E-03 | -1.0636E-05 | 4.4472E-05 | 0 | 0 |
| 10 | 3.7094 | -9.5023E-03 | -1.5085E-02 | 1.0602E-02 | -3.2062E-03 | 5.724E-05 | 0 | 0 |
| 11 | 3.9357 | 5.1955E-02 | -4.647E-02 | 4.2722E-02 | -1.6193E-02 | 2.2522E-03 | 8.6783E-05 | 0 |
| 12 | -1 | 3.5574E-02 | -6.7942E-02 | 6.1284E-02 | -2.717E-02 | 5.6042E-03 | -4.3142E-04 | 0 |
| 13 | -90 | -3.8688E-02 | -7.7062E-02 | 6.8119E-02 | -2.7488E-02 | 4.6923E-03 | -7.311E-04 | 1.7521E-04 |
| 14 | -90 | -4.539E-02 | -1.931E-02 | 1.845E-02 | -3.7775E-03 | -2.0274E-03 | 1.0766E-03 | -1.3619E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.82 | mm | 0.0553 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.14 | mm | 0.0571 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.55 | mm | 0.0684 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.58 | mm | 0.0446 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.07 | mm | 0.0486 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -440.07 | mm | 3.52 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -55.72 | mm | 0.446 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated -436.166): very weak lens (printed -440.07, table
  gives -436), printed rounding of radii is too coarse.
