# Miniature camera lens, 4 elements, 2 mm

- lens: US10739558B2/embodiment-2
- source: US10739558B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- f_number: 2
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 4 elements and 8 aspheric surfaces. The focal length is 2 mm at f/2, with a half field of 41.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.036 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.118 | 0.364 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 4.518 | 0.351 | air | asphere |
| 3 | -5.321 | 0.235 | 1.6422 / 22.41 | element 2, asphere |
| 4 | 12.725 | 0.06 | air | asphere |
| 5 | -1.738 | 0.618 | 1.5439 / 55.95 | element 3, asphere |
| 6 | -0.589 | 0.03 | air | asphere |
| 7 | 0.889 | 0.289 | 1.5439 / 55.95 | element 4, asphere |
| 8 | 0.442 | 0.296 | air | asphere |
| 9 | infinity | 0.21 | 1.5168 / 64.21 |  |
| 10 | infinity | 0.514 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -16.582 | 1.2561E+00 | -4.8663E+00 | 1.8369E+01 | -6.4015E+01 | 1.6904E+02 | -2.9253E+02 | 2.1698E+02 |
| 2 | -50.361 | -2.2403E-02 | -1.2078E+00 | -4.6245E+00 | 1.2999E+02 | -8.7899E+02 | 2.2129E+03 | -1.6095E+03 |
| 3 | 45.554 | -7.8682E-01 | -4.0308E+00 | 3.1428E+01 | -1.8769E+02 | 5.0247E+02 | -5.018E+02 | 3.8433E+01 |
| 4 | 95.839 | 3.6672E-01 | -7.7105E+00 | 3.9634E+01 | -1.2569E+02 | 2.4021E+02 | -2.5165E+02 | 1.1227E+02 |
| 5 | -5.565 | 1.3351E+00 | -9.88E+00 | 3.9675E+01 | -9.0875E+01 | 1.2458E+02 | -9.5036E+01 | 3.0666E+01 |
| 6 | -0.78689 | 6.6534E-01 | -2.8042E+00 | 1.0561E+01 | -2.932E+01 | 5.2805E+01 | -4.6914E+01 | 1.5602E+01 |
| 7 | -3.2194 | -1.2187E+00 | 1.5968E+00 | -9.4038E-01 | -8.1316E-02 | 3.8278E-01 | -1.5816E-01 | 1.7932E-02 |
| 8 | -3.2337 | -7.2517E-01 | 1.1166E+00 | -1.1682E+00 | 7.8825E-01 | -3.3376E-01 | 7.9469E-02 | -8.0072E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.62 | mm | 0.021 | printed | lens table of Embodiment 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.77 | mm | 0.0462 | printed | lens table of Embodiment 2 in text.md |
| f_element3 | focal length of element 3 in air |  | 1.37 | mm | 0.011 | printed | lens table of Embodiment 2 in text.md |
| f_element4 | focal length of element 4 in air |  | -2.08 | mm | 0.0166 | printed | lens table of Embodiment 2 in text.md |
| ih | image height of the chief ray, magnitude | 41.5 deg | 1.814 | mm | 0.0363 | printed | text of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the table prints -0.4 for the distance from the stop S1 to surface 1. The stop is then 0.4
  mm behind surface 1, which is 0.036 mm behind surface 2.
