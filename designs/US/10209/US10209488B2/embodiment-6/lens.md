# Wide-angle lens, 5 elements, 1.24 mm, f/1.94

- lens: US10209488B2/embodiment-6
- source: US10209488B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.24
- f_number: 1.94
- half_field_deg: 57.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 1.24 mm at f/1.94, with a half field of 57.6 degrees.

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
- Half field: 57.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.617 | 0.7 | 1.523 / 52.3 | element 1, asphere |
| 2 | -188.679 | 0.415 | air | asphere |
| 3 | infinity | 0.018 | air | stop |
| 4 | 3.455 | 0.641 | 1.544 / 56 | element 2, asphere |
| 5 | -1.03 | 0.046 | air | asphere |
| 6 | 1.952 | 0.18 | 1.671 / 19.5 | element 3, asphere |
| 7 | 1.267 | 0.127 | air | asphere |
| 8 | -2.021 | 0.599 | 1.544 / 56 | element 4, asphere |
| 9 | -0.552 | 0.032 | air | asphere |
| 10 | 1.004 | 0.28 | 1.671 / 19.5 | element 5, asphere |
| 11 | 0.46 | 0.5 | air | asphere |
| 12 | infinity | 0.15 | 1.517 / 64.2 |  |
| 13 | infinity | 0.161 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -26.875 | 1.679E-01 | -1.2648E-01 | 8.7073E-02 | -3.9032E-02 | 1.0451E-02 | -1.2674E-03 | 0 |
| 2 | 90 | 8.1404E-01 | -1.8227E+00 | 5.931E+00 | -1.2532E+01 | 1.8492E+01 | -1.1193E+01 | 0 |
| 4 | -60.801 | 7.5858E-02 | 5.0361E-01 | -7.055E+00 | -6.7242E+00 | 8.7018E+01 | 0 | 0 |
| 5 | 0.5237 | 1.6186E-01 | -1.6381E+00 | 1.4811E+01 | -5.0887E+01 | 5.1693E+01 | 0 | 0 |
| 6 | -70.829 | 4.4655E-01 | -6.8751E+00 | 3.0289E+01 | -6.4412E+01 | 6.1708E+01 | -2.189E+01 | 0 |
| 7 | -1.4131 | -8.2325E-03 | -2.8394E+00 | 1.0575E+01 | -1.7446E+01 | 1.267E+01 | -3.2334E+00 | 0 |
| 8 | -53.074 | 5.9203E-01 | -1.4661E-01 | -2.3299E+00 | 7.3833E+00 | -1.0881E+01 | 7.4923E+00 | -1.9396E+00 |
| 9 | -2.6505 | 3.3779E-01 | -2.7496E+00 | 9.1055E+00 | -1.1948E+01 | 7.5466E+00 | -2.282E+00 | 2.5757E-01 |
| 10 | -2.1384 | -8.6282E-01 | 1.3854E-01 | 2.0877E+00 | -4.2353E+00 | 3.7713E+00 | -1.5815E+00 | 2.5215E-01 |
| 11 | -3.8944 | -5.07E-01 | 6.7721E-01 | -5.9706E-01 | 3.2284E-01 | -1.0382E-01 | 1.87E-02 | -1.4929E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.24 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.08 | mm | 0.0406 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.54 | mm | 0.0123 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.02 | mm | 0.0482 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.22 | mm | 0.00976 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.6 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
