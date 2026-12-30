# Miniature camera lens, 6 elements, 3.615 mm, f/1.87

- lens: US11333859B2/embodiment-2
- source: US11333859B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.615
- f_number: 1.87
- half_field_deg: 38.64
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +--++- refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.615 mm at f/1.87, with a half field of 38.64 degrees.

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
- Half field: 38.64 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.286 | air | stop in the patent, stop |
| 2 | 1.665 | 0.593 | 1.5457 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 1.64 | 0.07 | air | 2 in the patent, asphere |
| 4 | 1.52 | 0.181 | 1.6672 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 1.443 | 0.264 | air | 4 in the patent, asphere |
| 6 | 3.638 | 0.383 | 1.5457 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | 3.502 | 0.037 | air | 6 in the patent, asphere |
| 8 | 2.891 | 0.395 | 1.5456 / 56.03 | 7 in the patent, element 4, asphere |
| 9 | -53.755 | 0.477 | air | 8 in the patent, asphere |
| 10 | 2.909 | 0.519 | 1.5457 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | -12.934 | 0.774 | air | 10 in the patent, asphere |
| 12 | 7.45 | 0.212 | 1.5456 / 56.03 | 11 in the patent, element 6, asphere |
| 13 | 1.573 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.321 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.61421 | -3.5291E-02 | 4.0048E-02 | -1.5196E-01 | 2.9569E-01 | -3.2096E-01 | 1.73E-01 | -3.4182E-02 |
| 3 | -15.103 | -8.9101E-02 | 2.2141E-01 | -3.196E-01 | 3.9073E-01 | -2.2912E-01 | -2.3483E-02 | 1.0125E-01 |
| 4 | -4.2101 | -4.2649E-01 | 5.3402E-01 | -2.8026E-01 | -1.0876E-02 | 5.727E-02 | -1.4803E-01 | 1.2368E-01 |
| 5 | -1.09 | -2.0788E-01 | 3.0359E-01 | -4.7683E-01 | 1.284E+00 | -2.3948E+00 | 2.0759E+00 | -7.929E-01 |
| 6 | 8.7208 | -4.0526E-02 | -4.3061E-02 | 1.234E-01 | -8.3619E-01 | 1.5958E+00 | -1.3534E+00 | 3.7956E-01 |
| 7 | -59.058 | -3.5267E-01 | -1.2819E-01 | 1.4727E+00 | -2.7531E+00 | 2.4457E+00 | -1.1026E+00 | 2.8921E-01 |
| 8 | 2.9339 | -6.6182E-01 | 4.2736E-01 | 1.3402E-01 | 4.5316E-01 | -1.7926E+00 | 1.7116E+00 | -5.2392E-01 |
| 9 | 2249.1 | -2.6506E-01 | 5.6787E-02 | 3.0387E-01 | -4.1079E-01 | 2.0851E-01 | -5.1792E-02 | -2.7809E-03 |
| 10 | -34.879 | -1.4474E-02 | -1.5093E-01 | -5.9769E-02 | 3.4552E-01 | -3.2953E-01 | 1.3733E-01 | -2.2915E-02 |
| 11 | -359.23 | -6.8635E-02 | -1.3982E-02 | -8.8883E-02 | 1.496E-01 | -7.8317E-02 | 1.711E-02 | -1.2205E-03 |
| 12 | -3376.8 | -3.0062E-01 | 1.3095E-01 | 2.1038E-03 | -1.5105E-02 | 4.2516E-03 | -4.4576E-04 | 1.207E-05 |
| 13 | -10.56 | -1.6046E-01 | 1.1953E-01 | -5.1514E-02 | 1.4225E-02 | -2.4703E-03 | 2.4475E-04 | -1.046E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.615 | mm | 0.0145 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.64 deg | 2.9335 | mm | 0.0587 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Index: the patent says that the index is at the d line, but 3 of the 4 materials are known glasses
  or plastics that have this index at 555 nm, and 1 fits the d line. So the line named in the patent
  is probably wrong. It is kept here as printed.
