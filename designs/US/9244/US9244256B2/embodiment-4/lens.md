# Miniature camera lens, 5 elements, 3.62 mm, f/2.06

- lens: US9244256B2/embodiment-4
- source: US9244256B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.62
- f_number: 2.06
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 3.62 mm at f/2.06, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.081 | air | stop |
| 2 | 3.156 | 0.433 | 1.544 / 55.9 | element 1, asphere |
| 3 | -50.527 | 0.05 | air | asphere |
| 4 | 3.109 | 0.298 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.244 | 0.3 | air | asphere |
| 6 | 9.333 | 0.557 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.672 | 0.477 | air | asphere |
| 8 | -0.559 | 0.4 | 1.639 / 23.5 | element 4, asphere |
| 9 | -1.154 | 0.126 | air | asphere |
| 10 | 1.396 | 1.222 | 1.544 / 55.9 | element 5, asphere |
| 11 | 13.657 | 0.8 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.705 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.2514 | -1.5362E-02 | -6.8169E-02 | 3.9153E-01 | -1.4119E+00 | 2.1958E+00 | -1.6917E+00 | 4.9425E-01 |
| 3 | -90 | 2.3497E-02 | 1.4782E-01 | -1.3362E+00 | 2.5562E+00 | -2.7753E+00 | 1.7598E+00 | -5.1058E-01 |
| 4 | -89.482 | 3.2031E-01 | -8.2337E-01 | 1.6675E+00 | -3.3245E+00 | 3.9769E+00 | -2.4023E+00 | 5.7641E-01 |
| 5 | -2.6588 | -9.8371E-02 | 1.2941E-01 | -3.4377E-02 | -7.2599E-01 | 1.2343E+00 | -8.417E-01 | 2.2497E-01 |
| 6 | 56.347 | -1.2799E-01 | -2.8798E-02 | -8.6162E-03 | 1.6186E-01 | -4.8761E-01 | 4.5181E-01 | -1.2526E-01 |
| 7 | -2.542 | -1.029E-01 | -7.3456E-02 | -1.0539E-01 | 4.3051E-01 | -5.1746E-01 | 3.0209E-01 | -6.6716E-02 |
| 8 | -1.4543 | 3.6263E-01 | -1.5857E+00 | 2.6144E+00 | -2.0087E+00 | 6.3915E-01 | 2.6378E-02 | -4.1317E-02 |
| 9 | -0.90541 | 2.0548E-01 | -5.3815E-01 | 6.872E-01 | -4.2542E-01 | 1.386E-01 | -2.2715E-02 | 1.7758E-03 |
| 10 | -2.0208 | -1.5227E-01 | 8.7624E-02 | -4.2065E-02 | 1.3764E-02 | -3.05E-03 | 4.0302E-04 | -2.2552E-05 |
| 11 | 29.859 | 4.7178E-02 | -6.039E-02 | 2.887E-02 | -8.6037E-03 | 1.5321E-03 | -1.4965E-04 | 6.0933E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.62 | mm | 0.0145 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.47 | mm | 0.0438 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.6 | mm | 0.117 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.88 | mm | 0.031 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.76 | mm | 0.0221 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
