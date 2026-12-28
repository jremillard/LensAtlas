# Miniature camera lens, 6 elements, 4.13 mm, f/2.4

- lens: US9939614B2/example-3
- source: US9939614B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.13
- f_number: 2.4
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens for forming an image on
an imaging element". It has 6 elements and 12 aspheric surfaces. The focal length is 4.13 mm at
f/2.4, with a half field of 36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.54 | 0.464 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 4.314 | 0.296 | air | stop, asphere |
| 3 | -8.838 | 0.47 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -1.831 | 0.047 | air | asphere |
| 5 | -2.295 | 0.292 | 1.6355 / 23.9 | element 3, asphere |
| 6 | -5.812 | 1.039 | air | asphere |
| 7 | -53.057 | 0.231 | 1.5346 / 56.1 | element 4, asphere |
| 8 | 13.648 | 0.061 | air | asphere |
| 9 | 85.665 | 0.296 | 1.5346 / 56.1 | element 5, asphere |
| 10 | 2.489 | 0.05 | air | asphere |
| 11 | 2.627 | 1.051 | 1.6142 / 26 | element 6, asphere |
| 12 | 2.995 | 0.25 | air | asphere |
| 13 | infinity | 0.238 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.119 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.935E-03 | -9.117E-03 | -1.112E-02 | 1.177E-02 | -3.881E-02 | -3.388E-03 | 1.51E-02 |
| 2 | 0 | -1.025E-02 | -3.8E-02 | 8.547E-03 | -3.584E-02 | 1.252E-02 | 1.376E-02 | 3.367E-02 |
| 3 | 0 | -8.189E-02 | 1.798E-01 | -5.324E-01 | 5.535E-01 | -4.665E-02 | -8.08E-02 | -4.768E-02 |
| 4 | 0 | -7.818E-03 | -9.421E-02 | 9.473E-02 | -6.182E-02 | 5.47E-02 | -6.955E-03 | -7.586E-02 |
| 5 | 0 | -2.114E-02 | -8.287E-02 | 1.22E-01 | -1.202E-01 | 6.902E-03 | 1.668E-01 | -2.063E-01 |
| 6 | 0 | -1.542E-02 | 2.58E-02 | -8.636E-04 | 1.974E-02 | -8.65E-03 | -5.952E-03 | 7.526E-03 |
| 7 | 0 | -5.532E-02 | -2.35E-02 | -3.188E-03 | 4.416E-03 | -1.616E-03 | -2.003E-04 | 2.989E-04 |
| 8 | 0 | -5.211E-02 | -1.916E-02 | -2.473E-03 | 1.181E-03 | 8.594E-04 | 1.698E-04 | -9.469E-05 |
| 9 | 0 | -4.723E-02 | -1.893E-02 | 1.185E-03 | 3.15E-03 | 7.818E-05 | -2.134E-04 | 1.42E-05 |
| 10 | 0 | -8.135E-02 | 4.227E-03 | 1.887E-03 | -1.201E-05 | -2.459E-05 | -1.45E-05 | 2.312E-07 |
| 11 | 0 | -9.707E-02 | 1.566E-02 | 2.515E-04 | -1.913E-04 | 4.065E-07 | -2.711E-06 | -8.073E-07 |
| 12 | 0 | -5.218E-02 | 4.522E-03 | 1.842E-05 | -4.945E-06 | -2.208E-06 | -3.43E-07 | 2.047E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.13 | mm | 0.0165 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
