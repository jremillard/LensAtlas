# Miniature camera lens, 5 elements, 3.591 mm, f/2.2

- lens: US12736787B2/embodiment-5
- source: US12736787B2
- example: Embodiment 5, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.591
- f_number: 2.2
- half_field_deg: 40.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.591 mm at
f/2.2, with a half field of 40.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.218 | air | stop |
| 2 | 1.56327364 | 0.62 | 1.544 / 55.9604 | element 1, asphere |
| 3 | -4.22824198 | 0.061 | air | asphere |
| 4 | -3.64423522 | 0.214 | 1.6355 / 23.89 | element 2, asphere |
| 5 | 3.83608615 | 0.224 | air | asphere |
| 6 | 3.76334784 | 0.362 | 1.6355 / 23.89 | element 3, asphere |
| 7 | 5.06382454 | 0.28 | air | asphere |
| 8 | -3.08386542 | 0.669 | 1.544 / 55.9604 | element 4, asphere |
| 9 | -0.98910249 | 0.649 | air | asphere |
| 10 | -0.87712484 | 0.403 | 1.5138 / 56.78 | element 5, asphere |
| 11 | -5.33661784 | 0.1 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.16 |  |
| 13 | infinity | 0.589 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.127253 | -8.976015E-02 | 2.476955E-01 | -2.678935E+00 | 1.068596E+01 | -2.334797E+01 | 2.573769E+01 | -1.17196E+01 |
| 3 | 0 | 2.440828E-01 | -3.143143E-01 | -7.45014E-01 | 5.004874E+00 | -1.292188E+01 | 1.476689E+01 | -6.194759E+00 |
| 4 | 5.149044 | 3.789966E-01 | -5.109291E-01 | -3.685933E-01 | 5.050184E+00 | -1.451976E+01 | 1.723675E+01 | -7.266677E+00 |
| 5 | 0 | 9.107241E-02 | -4.425704E-01 | 1.898373E+00 | -4.040459E+00 | 4.326419E+00 | -2.215511E+00 | 4.53243E-01 |
| 6 | 0 | -2.774022E-01 | 4.036266E-01 | -1.801455E+00 | 4.494432E+00 | -5.556583E+00 | 3.553915E+00 | -9.721683E-01 |
| 7 | 0 | -1.446233E-01 | 3.304192E-01 | -1.085692E+00 | 1.862773E+00 | -1.815722E+00 | 1.04914E+00 | -2.670243E-01 |
| 8 | -87.5695 | -3.498948E-01 | 1.09473E+00 | -1.580855E+00 | 1.293022E+00 | -6.490782E-01 | 1.903018E-01 | -2.470925E-02 |
| 9 | -0.6120375 | 1.544765E-01 | -4.591261E-02 | 2.987238E-01 | -3.289089E-01 | 1.605353E-01 | -3.806476E-02 | 3.77341E-03 |
| 10 | -2.447001 | 2.664415E-01 | -2.552737E-01 | 1.085226E-01 | -1.841012E-02 | -1.466728E-03 | 9.845152E-04 | -1.010518E-04 |
| 11 | 0 | 2.028593E-01 | -1.860226E-01 | 9.227018E-02 | -2.950861E-02 | 5.886721E-03 | -6.627959E-04 | 3.186075E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5912 | mm | 0.0144 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.1729 | mm | 0.0174 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.887 | mm | 0.0231 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 20.646 | mm | 0.165 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.3971 | mm | 0.0192 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.101 | mm | 0.0168 | printed | TABLE-US-00018 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.05 deg | 3.05 | mm | 0.061 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
