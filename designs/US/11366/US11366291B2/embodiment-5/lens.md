# Miniature camera lens, 3 elements, 1.8 mm, f/2.44

- lens: US11366291B2/embodiment-5
- source: US11366291B2
- example: Embodiment 5, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: 2.44
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 3 elements and 6 aspheric surfaces. The focal length is 1.8 mm at f/2.44, with a half field
of 39.2 degrees.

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
| 1 | infinity | 0.002 | air | stop in the patent, stop |
| 2 | 0.999 | 0.417 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -3.8 | 0.264 | air | 2 in the patent, asphere |
| 4 | -0.672 | 0.162 | 1.686 / 31.05 | 3 in the patent, element 2, asphere |
| 5 | -1.984 | 0.209 | air | 4 in the patent, asphere |
| 6 | 0.757 | 0.737 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 1.515 | 0.3 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 | 7 in the patent |
| 9 | infinity | 0.149 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.024341 | -3.03E-01 | -1.2291E-01 | -1.541E+01 | -1.7898E+02 | 7.5341E+03 | -1.0218E+05 | 6.9448E+05 |
| 3 | 44.637 | -7.7321E-01 | -1.3284E+01 | 3.2249E+02 | -5.5719E+03 | 6.0848E+04 | -4.17E+05 | 1.7448E+06 |
| 4 | 0.46652 | -1.8986E+00 | -3.9518E+01 | 1.4506E+03 | -2.4204E+04 | 2.5733E+05 | -1.6877E+06 | 6.5879E+06 |
| 5 | -4.7862 | -3.3279E+00 | -3.9897E+00 | 4.0355E+02 | -5.0006E+03 | 3.5851E+04 | -1.5297E+05 | 3.7998E+05 |
| 6 | -8.9399 | -1.4508E-01 | -4.3986E+00 | 2.6669E+01 | -8.638E+01 | 1.7683E+02 | -2.3185E+02 | 1.8764E+02 |
| 7 | -0.43118 | 8.5454E-02 | -2.2368E+00 | 5.852E+00 | -8.6285E+00 | 7.918E+00 | -4.5611E+00 | 1.596E+00 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -2.4292E+06 | 3.4561E+06 |
| 3 | -4.0799E+06 | 4.0806E+06 |
| 4 | -1.4071E+07 | 1.2697E+07 |
| 5 | -5.0711E+05 | 2.8006E+05 |
| 6 | -8.5083E+01 | 1.6496E+01 |
| 7 | -3.0902E-01 | 2.5293E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.2 deg | 1.75 | mm | 0.035 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
