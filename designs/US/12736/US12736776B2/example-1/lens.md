# Camera lens, 8 elements, 4.52 mm

- lens: US12736776B2/example-1
- source: US12736776B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.52
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 8 elements and 8 aspheric surfaces. The focal length is 4.52 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.13 | 0.609 | 1.553 / 71.7 | element 1 |
| 2 | 7.086 | 0.12 | air |  |
| 3 | 12.577 | 0.22 | 1.68 / 18.2 | element 2 |
| 4 | 5.822 | 0.1 | air |  |
| 5 | 5.527 | 0.319 | 1.535 / 55.7 | element 3 |
| 6 | 20.377 | 0.337 | air |  |
| 7 | -290.876 | 0.235 | 1.68 / 18.2 | element 4 |
| 8 | 333.647 | 0.172 | air |  |
| 9 | -5.614 | 0.266 | 1.535 / 55.7 | element 5, asphere |
| 10 | -6.107 | 0.157 | air | asphere |
| 11 | 3.839 | 0.233 | 1.614 / 25.9 | element 6, asphere |
| 12 | 2.896 | 0.242 | air | asphere |
| 13 | 6.584 | 0.47 | 1.544 / 56 | element 7, asphere |
| 14 | -3.044 | 0.578 | air | asphere |
| 15 | 17.919 | 0.38 | 1.535 / 55.7 | element 8, asphere |
| 16 | 1.489 | 0.2 | air | asphere |
| 17 | infinity | 0.11 | 1.517 / 64.2 |  |
| 18 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 9 | 5.79 | 6.299E-02 | 1.857E-02 | -9.672E-01 | 9.715E+00 | -9.78E+00 | 7.399E+00 | -4.387E+00 |
| 10 | 5.479 | 3.891E-02 | 1.167E-01 | -1.344E+00 | 9.703E+00 | -8.441E+00 | 5.094E+00 | -2.105E+00 |
| 11 | -9.239 | -9.045E-02 | 8.254E-02 | -2.513E-01 | -3.877E-02 | 7.425E-01 | -9.686E-01 | 6.825E-01 |
| 12 | -1.981 | -1.412E-01 | 3.577E-02 | -7.491E-02 | 9.454E-01 | -6.789E-01 | 3.263E-01 | -1.08E-01 |
| 13 | 5.29 | 5.189E-02 | -1.431E-01 | 6.152E-02 | 2.764E-01 | -1.563E-01 | 5.96E-02 | -1.577E-02 |
| 14 | -11.901 | 7.43E-02 | -4.38E-02 | -4.218E-02 | 1.033E-01 | -4.717E-02 | 1.496E-02 | -3.336E-03 |
| 15 | 2.81 | -2.295E-01 | 1.348E-01 | -5.658E-02 | -7.344E-04 | 2.922E-04 | -5.659E-05 | 6.89E-06 |
| 16 | -6.783 | -1.147E-01 | 6.8E-02 | -2.722E-02 | -2.177E-04 | 8.827E-05 | -1.682E-05 | 2.008E-06 |

| surface | A18 | A20 | A22 | A24 | A26 |
|---|---|---|---|---|---|
| 9 | 2.09E+00 | -7.785E-01 | 2.071E-01 | -3.374E-02 | 2.467E-03 |
| 10 | 5.731E-01 | -9.378E-02 | 6.83E-03 | 2.113E-04 | -4.871E-05 |
| 11 | -3.032E-01 | 8.751E-02 | -1.597E-02 | 1.679E-03 | -7.754E-05 |
| 12 | 2.478E-02 | -3.877E-03 | 3.955E-04 | -2.373E-05 | 6.361E-07 |
| 13 | 2.908E-03 | -3.67E-04 | 3.025E-05 | -1.468E-06 | 3.179E-08 |
| 14 | 5.213E-04 | -5.579E-05 | 3.892E-06 | -1.593E-07 | 2.897E-09 |
| 15 | -5.598E-07 | 3.047E-08 | -1.071E-09 | 2.203E-11 | -2.017E-13 |
| 16 | -1.595E-07 | 8.436E-09 | -2.862E-10 | 5.638E-12 | -4.905E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.52 | mm | 0.0181 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.26 | mm | 0.0421 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.94 | mm | 0.128 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.02 | mm | 0.112 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -225.46 | mm | 1.8 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -159.42 | mm | 1.28 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -21.01 | mm | 0.168 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 3.88 | mm | 0.031 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -3.05 | mm | 0.0244 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element2` (calculated -16.1539), `f_element4` (calculated -228.492), `f_element6` (calculated
  -21.1937). The patent means something else, or the number was misread.
