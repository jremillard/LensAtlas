# Miniature camera lens, 5 elements, 5.8 mm, f/2.6

- lens: US11726300B2/example-1
- source: US11726300B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.8
- f_number: 2.6
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 5.8 mm at f/2.6, with a half field of 24
degrees.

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
- Half field: 24.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4198 | 0.9 | 1.544 / 55.93 | element 1, asphere |
| 2 | 25.4659 | 0.0531 | air | asphere |
| 3 | 7.0447 | 0.24 | 1.661 / 20.37 | element 2, asphere |
| 4 | 2.2565 | 0.2275 | air | asphere |
| 5 | infinity | -0.044 | air | stop in the patent, stop |
| 6 | 3.3654 | 0.26 | 1.535 / 55.69 | element 3, asphere |
| 7 | 2.1197 | 1.5701 | air | asphere |
| 8 | -13.288 | 0.5726 | 1.671 / 19.24 | element 4, asphere |
| 9 | -5.623 | 0.2372 | air | asphere |
| 10 | -2.9044 | 0.3786 | 1.535 / 55.69 | element 5, asphere |
| 11 | -13.4132 | 0.6102 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.1142 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.006588456 | -1.361478E-03 | 1.159582E-04 | -5.16916E-03 | 2.829951E-03 | -2.686879E-03 | 1.225598E-03 | -5.995164E-04 |
| 2 | 0 | 5.021949E-03 | 1.816469E-02 | 2.413699E-02 | -3.660923E-02 | -6.71878E-03 | 3.253793E-02 | -1.373917E-02 |
| 3 | 0 | 2.369351E-03 | 1.608441E-01 | -2.992783E-01 | 7.725731E-01 | -1.256259E+00 | 1.061501E+00 | -3.511328E-01 |
| 4 | 1.700524 | 3.075795E-02 | 4.865807E-01 | -2.415816E+00 | 1.012343E+01 | -2.179693E+01 | 2.352764E+01 | -9.157153E+00 |
| 6 | 0 | 6.473803E-02 | -4.368833E-01 | 3.621573E+00 | -1.508344E+01 | 3.504419E+01 | -4.255383E+01 | 2.127053E+01 |
| 7 | 0 | 8.92188E-02 | -2.995977E-01 | 1.401276E+00 | -2.655455E+00 | -2.502801E+00 | 1.801201E+01 | -2.6124E+01 |
| 8 | 0 | -2.463007E-02 | -2.500153E-02 | 2.262694E-02 | 2.579428E-02 | -7.031459E-02 | 5.788E-02 | -2.323791E-02 |
| 9 | 0 | -5.04353E-02 | -5.944369E-03 | 5.632879E-02 | -5.495915E-02 | 2.323113E-02 | -4.868683E-03 | 5.195448E-04 |
| 10 | 0.5203101 | -2.368133E-01 | 4.109573E-01 | -3.685809E-01 | 2.137729E-01 | -8.304822E-02 | 2.152856E-02 | -3.561515E-03 |
| 11 | -78.84228 | -2.271601E-01 | 3.372931E-01 | -2.931077E-01 | 1.597987E-01 | -5.663645E-02 | 1.310494E-02 | -1.923596E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | 1.719063E-01 | 0 |
| 7 | 1.276E+01 | 0 |
| 8 | 4.656122E-03 | -3.729482E-04 |
| 9 | -3.437988E-05 | 2.182131E-06 |
| 10 | 3.391224E-04 | -1.412472E-05 |
| 11 | 1.635383E-04 | -6.147683E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.0 deg | 2.65 | mm | 0.053 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
