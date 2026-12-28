# Miniature camera lens, 5 elements, 3.24 mm, f/2.4

- lens: US9116325B2/example-2
- source: US9116325B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.24
- f_number: 2.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KONICA MINOLTA, INC. from the patent "Imaging lens system". It has 5
elements and 10 aspheric surfaces. The focal length is 3.24 mm at f/2.4.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.11 | air | stop |
| 2 | 1.595 | 0.46 | 1.5447 / 56.2 | element 1, asphere |
| 3 | -51.611 | 0.09 | air | asphere |
| 4 | 2.596 | 0.23 | 1.6347 / 23.9 | element 2, asphere |
| 5 | 1.185 | 0.28 | air | asphere |
| 6 | 3.488 | 0.43 | 1.5447 / 56.2 | element 3, asphere |
| 7 | -100 | 0.42 | air | asphere |
| 8 | -2.076 | 0.54 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -0.83 | 0.21 | air | asphere |
| 10 | -100 | 0.49 | 1.5447 / 56.2 | element 5, asphere |
| 11 | 1.055 | 0.56 | air | asphere |
| 12 | infinity | 0.11 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.292613 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.4095 | 7.3193E-03 | -2.0965E-02 | 9.1052E-02 | -1.267E-02 | 0 |
| 3 | 30 | 5.3274E-02 | 3.4692E-02 | 1.1872E-01 | 0 | 0 |
| 4 | -23.724 | -7.5902E-02 | 1.6927E-01 | -7.9608E-02 | 0 | 0 |
| 5 | -2.9883 | -1.3077E-01 | 3.7353E-01 | -3.7387E-01 | 1.5652E-01 | 0 |
| 6 | 3.3098 | -3.5098E-02 | -3.197E-02 | 7.5298E-02 | -1.8796E-02 | 0 |
| 7 | 30 | 1.3173E-02 | -2.0301E-02 | -4.2832E-02 | 1.9297E-02 | 2.7915E-02 |
| 8 | -21.186 | -2.139E-01 | 4.0736E-01 | -3.364E-01 | 1.1599E-01 | -1.1876E-02 |
| 9 | -3.8096 | -1.8968E-01 | 2.3028E-01 | -6.1004E-02 | 0 | 0 |
| 10 | -30 | -7.5032E-02 | 9.7472E-03 | 6.3551E-03 | -1.3521E-03 | 0 |
| 11 | -7.8932 | -6.7887E-02 | 1.475E-02 | -3.1805E-03 | 2.4926E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.24 | mm | 0.013 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Image height 2.285 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
