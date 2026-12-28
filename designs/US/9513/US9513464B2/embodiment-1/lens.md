# Miniature camera lens, 4 elements, 3.438 mm, f/2.23

- lens: US9513464B2/embodiment-1
- source: US9513464B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.438
- f_number: 2.23
- half_field_deg: 39.69
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 3.438 mm at
f/2.23, with a half field of 39.69 degrees.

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
- Half field: 39.69 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.466388 | 0.464 | 1.535 / 56.07 | element 1, stop, asphere |
| 2 | 7.91448 | 0.382 | air | asphere |
| 3 | -5.940659 | 0.397 | 1.535 / 56.07 | element 2, asphere |
| 4 | -1.551401 | 0.07 | air | asphere |
| 5 | -0.994576 | 0.71 | 1.642 / 22.46 | element 3, asphere |
| 6 | -1.683933 | 0.286 | air | asphere |
| 7 | 2.406736 | 0.873 | 1.535 / 56.07 | element 4, asphere |
| 8 | 1.36664 | 0.213 | air | asphere |
| 9 | infinity | 0.21 | 1.517 / 64.13 |  |
| 10 | infinity | 0.82 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.595426 | -4.32552E-04 | 1.103749E+00 | -8.796867E+00 | 3.981982E+01 | -1.102573E+02 | 1.900642E+02 | -2.000279E+02 |
| 2 | -7.056632 | -2.633963E-02 | 2.088207E-02 | -1.122861E-01 | -7.137813E-01 | 2.236312E+00 | -2.756305E+00 | 1.55708E+00 |
| 3 | -28.20679 | -1.367865E-01 | 3.135755E-01 | -6.149514E+00 | 3.883332E+01 | -1.463622E+02 | 3.339863E+02 | -4.56651E+02 |
| 4 | -1.88574 | -9.74526E-02 | -1.032177E+00 | 8.01623E+00 | -4.215882E+01 | 1.282874E+02 | -2.229568E+02 | 2.185571E+02 |
| 5 | 0.1013988 | 2.504976E-01 | -1.640463E+00 | 1.3547E+01 | -6.223343E+01 | 1.757259E+02 | -2.959459E+02 | 2.891641E+02 |
| 6 | -34.60337 | -9.580611E-01 | 3.303418E+00 | -8.544412E+00 | 1.602487E+01 | -2.036011E+01 | 1.703516E+01 | -8.966359E+00 |
| 7 | -48.60907 | -2.043197E-01 | 6.516636E-02 | 4.863926E-02 | -7.086809E-02 | 3.815824E-02 | -1.03293E-02 | 1.413303E-03 |
| 8 | -7.091499 | -8.148585E-02 | 3.050566E-02 | -8.218175E-03 | 1.186528E-03 | -1.305021E-04 | 2.886943E-05 | -6.459004E-06 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.179848E+02 | -3.023405E+01 |
| 2 | -2.06019E+00 | 2.02963E+00 |
| 3 | 3.436469E+02 | -1.084572E+02 |
| 4 | -1.124538E+02 | 2.357571E+01 |
| 5 | -1.509364E+02 | 3.243879E+01 |
| 6 | 2.684766E+00 | -3.481557E-01 |
| 7 | -8.701682E-05 | 1.566415E-06 |
| 8 | 6.571792E-07 | -2.325503E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4375 | mm | 0.0138 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.274 | mm | 0.0262 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.795 | mm | 0.0304 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.302 | mm | 0.0504 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.338 | mm | 0.0667 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.69 deg | 2.934 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
