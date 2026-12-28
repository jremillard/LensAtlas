# Miniature camera lens, 6 elements, 4.111 mm, f/2.2

- lens: US10871631B2/embodiment-1
- source: US10871631B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.111
- f_number: 2.2
- half_field_deg: 43.27
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.111 mm at f/2.2, with a half field of
43.27 degrees.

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
- Half field: 43.265 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop in the patent, stop |
| 2 | 2.129 | 0.419 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 11.268 | 0.04 | air | 2 in the patent, asphere |
| 4 | 4.333 | 0.25 | 1.8081 / 22.76 | 3 in the patent, element 2, asphere |
| 5 | 3.402 | 0.364 | air | 4 in the patent, asphere |
| 6 | -3.895 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -11.893 | 0.08 | air | 6 in the patent, asphere |
| 8 | 6.059 | 0.536 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -13.578 | 0.673 | air | 8 in the patent, asphere |
| 10 | 10.502 | 0.617 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.222 | 0.845 | air | 10 in the patent, asphere |
| 12 | -1.555 | 0.31 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.759 | 0.14 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.073832 | 1.2274E-02 | 1.1572E-02 | -1.0242E-02 | 1.6575E-02 | -4.4044E-03 | -9.585E-04 | 3.3082E-03 |
| 3 | -23.448 | 1.117E-02 | -4.4494E-03 | 1.9078E-02 | 5.6079E-03 | -3.5793E-03 | 2.9435E-03 | 2.605E-03 |
| 4 | -13.485 | -2.5821E-02 | -1.4102E-02 | 1.4462E-02 | 1.2946E-02 | 1.8982E-03 | -3.0259E-03 | -3.3293E-03 |
| 5 | -0.98113 | -6.4386E-02 | -1.1561E-02 | -4.0748E-03 | 1.868E-03 | 7.6899E-03 | 5.4177E-03 | -8.034E-03 |
| 6 | 10.137 | -2.2102E-02 | -4.3033E-03 | -2.2866E-02 | 3.0368E-03 | 6.2484E-05 | -1.9412E-03 | 8.3264E-03 |
| 7 | 63.913 | -3.5508E-02 | 4.392E-02 | 1.7417E-02 | -1.9015E-02 | 1.3759E-03 | -3.2372E-03 | 2.6283E-03 |
| 8 | -0.73491 | -9.9414E-02 | 5.2679E-02 | -2.4654E-03 | -2.7521E-03 | -1.4965E-04 | -2.0252E-04 | 2.9572E-04 |
| 9 | 30.259 | -7.224E-02 | -5.6976E-03 | -1.487E-03 | 3.4023E-03 | -3.989E-04 | 1.6082E-04 | 2.7792E-04 |
| 10 | 15.569 | -2.3442E-02 | 2.8511E-03 | -3.46E-03 | 2.1598E-04 | 5.696E-06 | 6.1203E-06 | 2.7794E-07 |
| 11 | -0.33982 | 3.2375E-02 | 4.9336E-03 | -1.952E-03 | 2.7133E-04 | -1.528E-06 | -3.0762E-07 | -2.4303E-07 |
| 12 | -2.866 | -4.1013E-02 | 8.1671E-03 | 1.7178E-04 | -6.4471E-05 | -6.7262E-06 | 1.1991E-06 | -4.5523E-08 |
| 13 | 3.6044 | -2.8342E-02 | 3.0158E-03 | -2.7046E-04 | 6.7015E-06 | -4.3335E-06 | 8.2665E-07 | -4.5378E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.111 | mm | 0.0164 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.265 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
