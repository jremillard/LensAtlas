# Miniature camera lens, 5 elements, 2.74 mm, f/2.02

- lens: US11914105B2/embodiment-2
- source: US11914105B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.74
- f_number: 2.02
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.74 mm at f/2.02, with a half field of
39.2 degrees.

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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.141 | air | stop in the patent, stop |
| 2 | 1.361 | 0.499 | 1.545 / 55.81 | 1 in the patent, element 1, asphere |
| 3 | 4.511 | 0.276 | air | 2 in the patent, asphere |
| 4 | 3.364 | 0.253 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 2.751 | 0.183 | air | 4 in the patent, asphere |
| 6 | -2.607 | 0.23 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | -6.442 | 0.026 | air | 6 in the patent, asphere |
| 8 | 32.828 | 0.7 | 1.545 / 55.81 | 7 in the patent, element 4, asphere |
| 9 | -0.83 | 0.134 | air | 8 in the patent, asphere |
| 10 | 2.454 | 0.325 | 1.545 / 55.81 | 9 in the patent, element 5, asphere |
| 11 | 0.633 | 0.5 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.349 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.1588 | -1.1472E-01 | 5.5438E-01 | -5.668E+00 | 2.701E+01 | -7.4069E+01 | 1.0568E+02 | -6.1806E+01 |
| 3 | -12.92 | -1.0076E-01 | -3.3175E-01 | 1.1291E+00 | -4.9588E+00 | 1.1237E+01 | -1.3801E+01 | 7.2588E+00 |
| 4 | -32.748 | -1.6007E-01 | -9.4457E-01 | 3.1833E+00 | -1.4341E+01 | 4.138E+01 | -8.0532E+01 | 1.2385E+02 |
| 5 | -66.935 | 3.1205E-01 | -2.3454E+00 | 8.2624E+00 | -2.165E+01 | 3.8032E+01 | -3.78E+01 | 1.8548E+01 |
| 6 | 3.6025 | 9.2038E-02 | -5.5079E-01 | 3.307E-01 | 1.2634E+01 | -3.9381E+01 | 3.6168E+01 | 2.1402E+01 |
| 7 | 10 | 5.6739E-01 | -4.0373E+00 | 9.0434E+00 | -2.8716E+00 | -1.764E+01 | 3.0061E+01 | -2.0628E+01 |
| 8 | 48 | 8.1011E-01 | -4.6584E+00 | 1.1436E+01 | -1.4604E+01 | 8.4848E+00 | 1.657E+00 | -5.9465E+00 |
| 9 | -1.0024 | 5.3555E-01 | -6.2797E-01 | -3.8086E-02 | 1.3974E+00 | -2.7282E+00 | 3.1659E+00 | -2.1472E+00 |
| 10 | -87 | -2.6344E-01 | -7.3212E-02 | 1.8612E-01 | -1.6652E-02 | -7.1133E-02 | 4.6731E-02 | -1.3827E-02 |
| 11 | -4.8684 | -2.6022E-01 | 2.1638E-01 | -1.3866E-01 | 6.2224E-02 | -1.8236E-02 | 3.1187E-03 | -2.438E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | -1.2281E+02 | 5.3271E+01 |
| 5 | -5.7622E+00 | 3.7698E+00 |
| 6 | -5.9873E+01 | 3.0205E+01 |
| 7 | 5.9326E+00 | -3.7392E-01 |
| 8 | 3.6183E+00 | -7.8472E-01 |
| 9 | 7.6041E-01 | -1.0836E-01 |
| 10 | 2.0864E-03 | -1.3114E-04 |
| 11 | 1.7728E-06 | 3.0017E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.74 | mm | 0.011 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.2 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
