# Wide-angle lens, 6 elements, 2.03 mm, f/2.26

- lens: US10317646B2/embodiment-4
- source: US10317646B2
- example: Embodiment 4, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.03
- f_number: 2.26
- half_field_deg: 62.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging module, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.03 mm at f/2.26, with a half field of 62.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 62.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.033 | 0.437 | 1.545 / 56.1 | element 1, asphere |
| 2 | 1.438 | 0.294 | air | asphere |
| 3 | 1.234 | 0.419 | 1.584 / 28.2 | element 2, asphere |
| 4 | 2.02 | 0.378 | air | asphere |
| 5 | infinity | 0.005 | air | stop |
| 6 | 4.874 | 0.575 | 1.544 / 56 | element 3, asphere |
| 7 | -1.659 | 0.224 | air | asphere |
| 8 | -8.454 | 0.642 | 1.544 / 56 | element 4, asphere |
| 9 | -1.207 | 0.165 | air | asphere |
| 10 | -0.541 | 0.302 | 1.66 / 20.4 | element 5, asphere |
| 11 | -0.952 | 0.172 | air | asphere |
| 12 | 1.403 | 1.037 | 1.544 / 56 | element 6, asphere |
| 13 | 1.759 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.80586 | 6.0767E-02 | -1.7037E-02 | 4.5125E-03 | -7.0316E-04 | 5.4062E-05 | 0 | 0 |
| 2 | -0.68197 | -1.8668E-01 | 1.7613E-01 | -7.7048E-02 | 2.9967E-02 | -8.0419E-03 | 0 | 0 |
| 3 | -1.8665 | -1.2231E-01 | 9.5596E-02 | 2.5056E-01 | -1.7343E-01 | -3.6854E-02 | 0 | 0 |
| 4 | -0.31239 | 2.1357E-01 | -7.2555E-01 | 5.5988E+00 | -1.2312E+01 | 1.1478E+01 | 0 | 0 |
| 6 | -18.919 | 9.8535E-03 | -1.6774E-01 | 7.0381E-01 | -2.463E+00 | 2.0611E+00 | 0 | 0 |
| 7 | -0.10782 | -1.8513E-01 | 2.6465E-02 | -3.7936E-01 | 8.6945E-01 | -1.1611E+00 | 0 | 0 |
| 8 | -90 | -2.5632E-01 | 2.1224E-01 | -2.6678E-01 | -5.7888E-02 | 1.0398E+00 | -1.7667E+00 | 9.1694E-01 |
| 9 | -0.47654 | -1.3866E-01 | 1.2454E+00 | -3.3237E+00 | 3.5526E+00 | -1.4539E+00 | -1.2393E-01 | 1.936E-01 |
| 10 | -1.0289 | 1.2966E+00 | -1.0609E+00 | -9.7385E-01 | 2.548E+00 | -2.357E+00 | 1.0896E+00 | -1.9375E-01 |
| 11 | -1.1152 | 6.4955E-01 | -4.9352E-01 | 1.0723E-01 | 7.6851E-02 | -5.6787E-02 | 1.4481E-02 | -1.3895E-03 |
| 12 | -0.70703 | -2.7511E-01 | 1.4487E-01 | -7.0485E-02 | 2.278E-02 | -4.3133E-03 | 4.3387E-04 | -1.8117E-05 |
| 13 | -1.3215 | -1.0389E-01 | 3.4848E-02 | -9.8815E-03 | 2.0009E-03 | -2.7813E-04 | 2.2936E-05 | -8.0435E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.03 | mm | 0.00812 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.31 | mm | 0.0185 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.53 | mm | 0.0362 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.35 | mm | 0.0188 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.51 | mm | 0.0201 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.68 | mm | 0.0214 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.29 | mm | 0.0503 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
