# Miniature camera lens, 4 elements, 5.55 mm, f/2

- lens: US9429735B2/embodiment-2
- source: US9429735B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.55
- f_number: 2
- half_field_deg: 22.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 5.55 mm at f/2, with a half field of 22.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.222 | 0.75 | 1.544 / 55.9 | element 1, asphere |
| 2 | -14.746 | -0.092 | air | asphere |
| 3 | infinity | 1.006 | air | stop |
| 4 | 7.976 | 1.919 | 1.65 / 21.5 | element 2, asphere |
| 5 | 2.33 | 0.277 | air | asphere |
| 6 | 4.521 | 2.5 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.278 | 0.07 | air | asphere |
| 8 | 2.914 | 0.6 | 1.535 / 55.7 | element 4, asphere |
| 9 | 0.903 | 1 | air | asphere |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -24.222 | -8.0814E-03 | -2.6431E-03 | 2.8629E-04 | -2.9187E-04 | 0 | 0 |
| 2 | 56.116 | -2.5733E-02 | 3.3161E-03 | -1.0385E-03 | 3.427E-05 | 0 | 0 |
| 4 | 0 | -3.1011E-02 | 2.7457E-03 | 8.4116E-04 | -3.2717E-04 | -7.5006E-05 | 3.4137E-05 |
| 5 | -3.8171 | -1.6005E-02 | -1.6018E-03 | 1.2236E-03 | -2.7477E-04 | 2.9149E-05 | 9.9425E-07 |
| 6 | 0.062622 | -1.4079E-02 | -5.3609E-03 | 3.9704E-04 | 3.7023E-04 | -2.154E-05 | -3.4184E-06 |
| 7 | -3.6508 | -1.0884E-02 | -5.3338E-03 | 2.6413E-03 | -6.1543E-04 | 8.0636E-05 | -2.994E-06 |
| 8 | -34.65 | -9.5129E-03 | -1.3764E-02 | 5.42E-03 | -8.0889E-04 | 4.3918E-05 | 0 |
| 9 | -4.1313 | -3.6008E-02 | 3.4877E-03 | 2.1474E-05 | -4.9431E-05 | 3.448E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.55 | mm | 0.0222 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.81 | mm | 0.0785 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.84 | mm | 0.0467 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.16 | mm | 0.0173 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.73 | mm | 0.0218 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.89 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
