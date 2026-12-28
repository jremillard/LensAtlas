# Miniature camera lens, 5 elements, 2.51 mm, f/2.38

- lens: US9128266B2/embodiment-5
- source: US9128266B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.51
- f_number: 2.38
- half_field_deg: 41.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.51 mm at f/2.38, with a half field of 41.3 degrees.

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
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.779 | 0.265 | 1.544 / 55.9 | element 1, asphere |
| 2 | -2.852 | 0 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 15.949 | 0.349 | 1.544 / 55.9 | element 2, asphere |
| 5 | -10.481 | 0.307 | air | asphere |
| 6 | -2.188 | 0.2 | 1.65 / 21.4 | element 3, asphere |
| 7 | -3.099 | 0.133 | air | asphere |
| 8 | -1.326 | 0.515 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.235 | 0.162 | air | asphere |
| 10 | 0.911 | 0.506 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.807 | 0.8 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.305 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 26.387 | -1.629E-01 | 4.3676E-01 | -2.8716E+00 | 1.6116E+01 | -4.4641E+01 | 6.3982E+01 | -3.6719E+01 |
| 2 | -6.0994 | -5.3198E-03 | 4.2746E-01 | 1.3356E+00 | -1.0302E+01 | 2.955E+01 | -2.2166E+01 | -6.939E+00 |
| 4 | -20 | -6.4074E-02 | 4.3424E-01 | -5.84E-01 | -8.0257E+00 | 2.8429E+01 | -4.0899E+01 | 1.4223E+01 |
| 5 | -20 | -5.227E-01 | -2.5881E-01 | 6.9108E-01 | -5.0213E+00 | 1.1842E+01 | -1.2005E+01 | 2.0781E+00 |
| 6 | 6.2564 | -5.1579E-01 | -1.012E+00 | 3.1399E+00 | -6.721E+00 | 2.4503E+01 | -3.5358E+01 | 1.7948E+01 |
| 7 | 0.85914 | -5.195E-02 | 6.457E-01 | -3.907E+00 | 8.7331E+00 | -9.5658E+00 | 4.847E+00 | -5.3548E-01 |
| 8 | -3.0218 | 4.1714E-01 | 1.3601E+00 | -6.8153E+00 | 1.297E+01 | -1.352E+01 | 7.4613E+00 | -1.7935E+00 |
| 9 | 0.0074024 | -2.3934E-01 | 9.0475E-01 | -6.2498E-01 | 9.2376E-02 | 3.5387E-01 | -3.7327E-01 | 1.215E-01 |
| 10 | -3.6289 | -3.1398E-01 | 3.2812E-01 | -3.0533E-01 | 1.9197E-01 | -7.0495E-02 | 1.4033E-02 | -1.2023E-03 |
| 11 | -2.0669 | -3.1044E-01 | 2.6012E-01 | -1.6582E-01 | 7.1397E-02 | -1.9708E-02 | 3.1616E-03 | -2.2228E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.51 | mm | 0.01 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.87 | mm | 0.031 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 11.68 | mm | 0.0934 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.55 | mm | 0.1 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.07 | mm | 0.0886 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 19.02 | mm | 0.152 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
