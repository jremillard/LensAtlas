# Miniature camera lens, 5 elements, 2.49 mm, f/2.8

- lens: US9086559B2/embodiment-3
- source: US9086559B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.49
- f_number: 2.8
- half_field_deg: 43.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, optical imaging device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.49 mm at f/2.8, with a half field of 43.1 degrees.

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
- Half field: 43.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.457 | 0.489 | 1.535 / 56.3 | element 1, asphere |
| 2 | 4.994 | 0.129 | air | asphere |
| 3 | infinity | 0.124 | air | stop |
| 4 | -1.603 | 0.286 | 1.53 / 55.8 | element 2, asphere |
| 5 | -1.317 | 0.03 | air | asphere |
| 6 | -1.828 | 0.255 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.868 | 0.377 | air | asphere |
| 8 | -0.937 | 0.511 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.713 | 0.03 | air | asphere |
| 10 | 1.208 | 0.46 | 1.543 / 56.5 | element 5, asphere |
| 11 | 0.683 | 0.55 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.444 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.9778 | -4.0122E-03 | 1.0242E-01 | -2.5968E-01 | 1.4186E-01 | 5.1578E-01 | -8.4205E-01 | 0 |
| 2 | -1.1596 | 1.0049E-01 | -5.5145E-01 | 1.7246E+00 | -4.8721E+00 | 6.6521E+00 | -3.7821E+00 | 0 |
| 4 | -10.141 | -3.2919E-01 | 4.6193E-01 | -4.5979E+00 | 1.0211E+01 | -1.4236E+01 | 7.866E+00 | 0 |
| 5 | -9.0299 | -2.4063E-01 | 3.6924E-01 | -1.0499E+00 | 1.5997E+00 | -1.3744E+00 | 5.3086E-01 | 0 |
| 6 | -0.22525 | -1.3806E-01 | 1.979E-01 | 1.0913E-01 | -2.0316E-01 | 2.8623E-01 | -6.4012E-02 | 0 |
| 7 | -12.112 | -4.6796E-01 | 1.0109E+00 | -1.0761E+00 | 4.5082E-01 | -5.3561E-02 | 0 | 0 |
| 8 | -4.9779 | -3.3974E-01 | 1.2238E+00 | -1.7491E+00 | 1.4656E+00 | -7.8852E-01 | 2.6809E-01 | -4.5768E-02 |
| 9 | -2.945 | -3.6551E-01 | 6.7104E-01 | -7.7715E-01 | 6.0636E-01 | -2.6553E-01 | 6.021E-02 | -5.018E-03 |
| 10 | -2.4702 | -2.1517E-01 | 6.9679E-02 | -1.2351E-02 | 2.8121E-03 | -8.0906E-04 | 1.3292E-04 | -9.3371E-06 |
| 11 | -3.4152 | -1.2018E-01 | 4.1493E-02 | -9.7807E-03 | 1.1936E-03 | -2.5404E-05 | -1.2871E-05 | 7.4377E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.49 | mm | 0.00996 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.67 | mm | 0.0294 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.35 | mm | 0.0828 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 125.27 | mm | 1 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.12 | mm | 0.025 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.18 | mm | 0.0334 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
