# Miniature camera lens, 6 elements, 4.184 mm, f/2.2

- lens: US10495853B2/embodiment-2
- source: US10495853B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.184
- f_number: 2.2
- half_field_deg: 42.99
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Ptd. Ltd. from the patent "Camera Optical Lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.184 mm at f/2.2, with a half field of
42.99 degrees.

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
- Half field: 42.995 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.185 | air | stop in the patent, stop |
| 2 | 2.535 | 0.336 | 1.618 / 63.4 | 1 in the patent, element 1, asphere |
| 3 | 8.898 | 0.035 | air | 2 in the patent, asphere |
| 4 | 1.999 | 0.23 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 1.715 | 0.461 | air | 4 in the patent, asphere |
| 6 | -34.409 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 10.002 | 0.05 | air | 6 in the patent, asphere |
| 8 | 10.909 | 0.647 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -5.118 | 0.622 | air | 8 in the patent, asphere |
| 10 | 16.337 | 0.607 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.301 | 0.821 | air | 10 in the patent, asphere |
| 12 | -2.195 | 0.3 | 1.7292 / 54.68 | 11 in the patent, element 6, asphere |
| 13 | 7.07 | 0.18 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0378 | 1.8179E-02 | -8.6658E-03 | 1.7514E-02 | 9.693E-03 | -1.4321E-02 | 1.3684E-02 | -2.0155E-03 |
| 3 | -137.8 | 1.6755E-02 | 1.9659E-02 | 6.7948E-03 | 2.3748E-02 | -1.0262E-02 | -3.904E-02 | 3.7482E-02 |
| 4 | 0.18733 | -8.3357E-02 | 3.8812E-02 | 1.8357E-02 | -2.6349E-02 | -1.5377E-02 | 9.2262E-03 | 1.9336E-03 |
| 5 | 0 | -7.3408E-02 | -6.1891E-03 | 3.6008E-02 | -1.8956E-02 | -2.0494E-02 | 4.0379E-03 | 5.4385E-03 |
| 6 | 0 | -7.3468E-02 | -8.5498E-03 | 8.2561E-04 | -2.9448E-03 | -6.0526E-03 | 1.3774E-02 | -1.6343E-03 |
| 7 | 56.708 | -8.7847E-02 | 2.4778E-02 | 6.419E-03 | -1.0364E-02 | 5.8715E-03 | 3.9402E-04 | -8.0223E-04 |
| 8 | 38.945 | -7.4766E-02 | 4.1712E-02 | -3.0507E-03 | -1.1143E-03 | 5.2404E-04 | -4.8564E-04 | 1.9384E-04 |
| 9 | -0.0090176 | -6.8556E-02 | 5.3753E-03 | -4.4336E-03 | 3.452E-03 | -1.6171E-03 | 2.1527E-04 | 3.2156E-04 |
| 10 | 79.186 | -4.2396E-02 | 9.1996E-03 | -4.753E-03 | 4.4998E-04 | -6.6099E-05 | -8.7609E-06 | 3.9215E-07 |
| 11 | -0.63052 | 2.9792E-02 | 6.5853E-03 | -2.1753E-03 | 2.1984E-04 | -6.2335E-06 | -4.962E-07 | 4.1553E-08 |
| 12 | -4.6858 | -3.3304E-02 | 6.8815E-03 | 9.4272E-05 | -6.8067E-05 | -5.7361E-06 | 1.4058E-06 | -5.9316E-08 |
| 13 | 3.742 | -3.7005E-02 | 4.2456E-03 | -2.7498E-04 | 4.7037E-06 | -4.4337E-06 | 8.2135E-07 | -4.123E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.184 | mm | 0.0167 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.995 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
