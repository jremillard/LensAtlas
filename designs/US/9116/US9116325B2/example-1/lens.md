# Miniature camera lens, 5 elements, 3.24 mm, f/2.4

- lens: US9116325B2/example-1
- source: US9116325B2
- example: Example 1, TABLE-US-00001 in text.md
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
| 2 | 1.601 | 0.46 | 1.5447 / 56.2 | element 1, asphere |
| 3 | -52.308 | 0.09 | air | asphere |
| 4 | 2.555 | 0.23 | 1.6347 / 23.9 | element 2, asphere |
| 5 | 1.174 | 0.28 | air | asphere |
| 6 | 3.562 | 0.43 | 1.5447 / 56.2 | element 3, asphere |
| 7 | -79.76 | 0.4 | air | asphere |
| 8 | -2.023 | 0.56 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -0.828 | 0.29 | air | asphere |
| 10 | -33.108 | 0.41 | 1.5447 / 56.2 | element 5, asphere |
| 11 | 1.094 | 0.55 | air | asphere |
| 12 | infinity | 0.11 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.302831 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.4298 | 8.8209E-03 | -2.2884E-02 | 9.9955E-02 | -2.035E-02 | 0 |
| 3 | -30 | 5.3259E-02 | 3.9459E-02 | 1.181E-01 | 0 | 0 |
| 4 | -24.111 | -7.7925E-02 | 1.7032E-01 | -8.1416E-02 | 0 | 0 |
| 5 | -3.1704 | -1.2692E-01 | 3.7367E-01 | -3.7843E-01 | 1.5856E-01 | 0 |
| 6 | 3.609 | -3.7223E-02 | -3.7403E-02 | 9.1073E-02 | -2.9671E-02 | 0 |
| 7 | 25.296 | 1.43E-02 | 9.6969E-03 | -1.002E-01 | 8.1413E-02 | 0 |
| 8 | -20.943 | -2.471E-01 | 5.2088E-01 | -4.7233E-01 | 2.0566E-01 | -3.5669E-02 |
| 9 | -3.6289 | -1.9124E-01 | 2.3722E-01 | -6.2971E-02 | 0 | 0 |
| 10 | 26.758 | -5.175E-02 | -3.6361E-03 | 8.585E-03 | -1.3589E-03 | 0 |
| 11 | -7.9207 | -6.5028E-02 | 1.3152E-02 | -2.918E-03 | 2.4724E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.24 | mm | 0.013 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 2.285 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
