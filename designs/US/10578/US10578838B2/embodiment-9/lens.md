# Miniature camera lens, 5 elements, 5.19 mm, f/2.75

- lens: US10578838B2/embodiment-9
- source: US10578838B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.19
- f_number: 2.75
- half_field_deg: 32.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 5.19 mm at f/2.75, with a half field of 32.1 degrees.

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
- Half field: 32.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4 | 0.713 | 1.545 / 56.1 | element 1, asphere |
| 2 | -118.552 | 0.072 | air | stop, asphere |
| 3 | 221.574 | 0.2 | 1.65 / 21.5 | element 2, asphere |
| 4 | 2.419 | 0.198 | air | asphere |
| 5 | infinity | 0.25 | air |  |
| 6 | 75.931 | 0.421 | 1.66 / 20.4 | element 3, asphere |
| 7 | -17.521 | 0.249 | air | asphere |
| 8 | -4.255 | 0.25 | 1.639 / 23.5 | element 4, asphere |
| 9 | -3.525 | 1.171 | air | asphere |
| 10 | 194.039 | 0.36 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.372 | 0.3 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.599 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.27311 | -2.9171E-03 | 1.9887E-01 | -1.1341E+00 | 4.1214E+00 | -9.3186E+00 | 1.3268E+01 | -1.1528E+01 |
| 2 | 90 | 1.4471E-01 | -7.2663E-01 | 4.1985E+00 | -1.9949E+01 | 6.481E+01 | -1.3433E+02 | 1.6929E+02 |
| 3 | -99 | 2.3247E-01 | -1.3458E+00 | 8.0133E+00 | -3.8649E+01 | 1.2774E+02 | -2.7153E+02 | 3.5301E+02 |
| 4 | -2.3992 | 1.5648E-01 | 2.8374E-01 | -6.6223E+00 | 4.8446E+01 | -1.9528E+02 | 4.7744E+02 | -7.0176E+02 |
| 6 | -99 | -2.3558E-02 | -1.3527E-02 | -2.0239E-01 | 2.8177E+00 | -1.4154E+01 | 3.8219E+01 | -5.6511E+01 |
| 7 | 43.185 | -1.7637E-01 | 4.3792E-01 | -2.7063E+00 | 8.1051E+00 | -1.3616E+01 | 9.988E+00 | 4.0515E+00 |
| 8 | -33.87 | -2.2459E-01 | -7.1187E-01 | 6.0399E+00 | -2.9184E+01 | 8.217E+01 | -1.4378E+02 | 1.5573E+02 |
| 9 | -0.91959 | -7.0411E-02 | -9.7671E-02 | 8.6347E-01 | -2.9281E+00 | 5.3991E+00 | -5.4669E+00 | 3.0279E+00 |
| 10 | 90 | -3.7777E-01 | 4.6748E-01 | -4.3725E-01 | 3.0038E-01 | -1.4325E-01 | 4.5756E-02 | -9.2852E-03 |
| 11 | -33.505 | -1.8115E-01 | 1.4923E-01 | -8.7695E-02 | 3.3003E-02 | -7.0632E-03 | 5.0241E-04 | 1.124E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 5.5924E+00 | -1.1614E+00 |
| 2 | -1.1807E+02 | 3.4896E+01 |
| 3 | -2.5501E+02 | 7.8281E+01 |
| 4 | 5.7062E+02 | -1.9719E+02 |
| 6 | 4.3454E+01 | -1.3573E+01 |
| 7 | -1.152E+01 | 5.3787E+00 |
| 8 | -9.5532E+01 | 2.5193E+01 |
| 9 | -8.5154E-01 | 9.2873E-02 |
| 10 | 1.074E-03 | -5.3539E-05 |
| 11 | -2.6993E-05 | 1.6971E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.19 | mm | 0.0208 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.54 | mm | 0.0203 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.76 | mm | 0.0301 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 21.61 | mm | 0.173 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 28.39 | mm | 0.227 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.42 | mm | 0.0354 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
