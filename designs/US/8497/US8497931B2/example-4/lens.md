# Miniature camera lens, 4 elements, 3.96 mm

- lens: US8497931B2/example-4
- source: US8497931B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.96
- f_number: 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image taking optical system and
image pickup apparatus equipped with same". It has 4 elements and 8 aspheric surfaces. The focal
length is 3.96 mm.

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
- Field: image heights up to 2.856.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.643 | 0.58 | 1.53368 / 55.9 | element 1, asphere |
| 3 | -6.92 | 0.05 | air | asphere |
| 4 | 11.636 | 0.35 | 1.61421 / 25.6 | element 2, asphere |
| 5 | 2.165 | 0.83 | air | asphere |
| 6 | -2.312 | 0.44 | 1.53368 / 55.9 | element 3, asphere |
| 7 | -0.826 | 0.14 | air | asphere |
| 8 | -4.818 | 0.56 | 1.53368 / 55.9 | element 4, asphere |
| 9 | 1.351 | 0.8 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.1 | air |  |
| 12 | infinity | 0.4 | 1.5255 / 62.5 |  |
| 13 | infinity | 0.018 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.3 | -1.41478E-02 | -4.30498E-02 | -6.2029E-02 | 1.23895E-02 | 1.30949E-03 | 3.28896E-02 |
| 3 | 30.668 | -4.5229E-02 | -6.12369E-02 | -6.13748E-02 | 8.19403E-02 | 9.13529E-02 | 4.10486E-01 |
| 4 | 0.026 | -3.2913E-02 | -4.99091E-02 | 5.93086E-02 | 1.62547E-01 | 2.5499E-01 | -1.24494E-01 |
| 5 | -2.054 | 4.80952E-02 | -4.84885E-04 | -3.7419E-02 | 1.83169E-01 | 9.61754E-02 | -1.86825E-01 |
| 6 | 0.67 | -7.85923E-02 | 2.23954E-02 | -1.29784E-02 | -2.49203E-03 | 2.80051E-02 | -5.81167E-02 |
| 7 | -3.25 | -1.6221E-01 | 7.82087E-02 | -8.21294E-03 | 7.86795E-03 | -3.45497E-03 | -2.30197E-03 |
| 8 | 0.472 | -8.23469E-03 | -1.21244E-02 | 8.70248E-03 | -1.73017E-03 | 2.66096E-04 | -4.87987E-05 |
| 9 | -12.6 | -7.45169E-02 | 2.16041E-02 | -7.44833E-03 | 1.59104E-03 | -2.30646E-04 | 1.77307E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.96 | mm | 0.0158 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.618 | mm | 0.00647 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
