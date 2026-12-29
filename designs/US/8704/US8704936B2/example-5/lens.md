# Miniature camera lens, 4 elements, 3.59 mm

- lens: US8704936B2/example-5
- source: US8704936B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.59
- f_number: 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image forming optical system, image
pickup apparatus using the same, and information processing apparatus". It has 4 elements and 8
aspheric surfaces. The focal length is 3.59 mm.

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
- Field: image heights up to 3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.463 | 0.55 | 1.53463 / 56.22 | element 1, asphere |
| 3 | -6.884 | 0.05 | air | asphere |
| 4 | -2262.705 | 0.28 | 1.61417 / 25.64 | element 2, asphere |
| 5 | 2.229 | 0.55 | air | asphere |
| 6 | -2.627 | 0.52 | 1.53463 / 56.22 | element 3, asphere |
| 7 | -1.169 | 0.43 | air | asphere |
| 8 | -2788.366 | 0.67 | 1.53463 / 56.22 | element 4, asphere |
| 9 | 1.718 | 0.37 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.235 | -2.76954E-02 | 1.48336E-01 | -5.3393E-01 | 7.81816E-01 | -4.25614E-01 | 5.17623E-02 | -3.49565E-01 |
| 3 | -9.579 | 2.64908E-01 | -9.49443E-01 | 7.14918E-01 | 1.03706E+00 | -9.87431E-01 | -6.00998E-01 | -8.78512E-01 |
| 4 | 9646668.461 | 3.52285E-01 | -1.04991E+00 | 3.29078E-01 | 2.25296E+00 | 7.51096E-02 | -6.64613E+00 | 4.10061E+00 |
| 5 | -0.851 | 1.52746E-01 | -8.10654E-02 | -5.13915E-01 | 1.14627E+00 | 5.6209E-01 | -2.93801E+00 | 1.7828E+00 |
| 6 | -3.072 | -6.1352E-02 | 3.585E-02 | -9.90242E-02 | 1.14086E-01 | -4.04065E-02 | 0 | 0 |
| 7 | -4.464 | -2.15279E-01 | 2.18995E-01 | -2.57562E-01 | 1.92028E-01 | -4.53413E-02 | 0 | 0 |
| 8 | -873468281904 | -7.77002E-02 | -5.8536E-03 | 2.09113E-02 | -6.87374E-03 | 9.50254E-04 | -5.06446E-05 | 0 |
| 9 | -6.438 | -7.7722E-02 | 2.52121E-02 | -6.95746E-03 | 1.11835E-03 | -9.67326E-05 | 4.21754E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.59 | mm | 0.0144 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
