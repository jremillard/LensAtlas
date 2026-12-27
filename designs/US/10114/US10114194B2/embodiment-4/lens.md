# Miniature camera lens, 3 elements, 2.396 mm

- lens: US10114194B2/embodiment-4
- source: US10114194B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.396
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 3 elements and 8 aspheric surfaces. The focal length is 2.396 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.044 | air | stop, asphere |
| 2 | 2.327267435 | 1.169 | 1.545 / 55.99 | element 1, asphere |
| 3 | -1.28628031 | 0.287 | air | asphere |
| 4 | infinity | 0 | air | asphere |
| 5 | -0.47876464 | 0.431 | 1.643 / 22.47 | element 2, asphere |
| 6 | -0.909660474 | 0.035 | air | asphere |
| 7 | 1.28469498 | 0.72 | 1.545 / 55.99 | element 3, asphere |
| 8 | 2.338233669 | 0.358 | air | asphere |
| 9 | infinity | 0.93 | 1.517 / 64.13 |  |
| 10 | infinity | 0.208 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.3742374 | -9.127201E-01 | 4.530149E+01 | -1.206681E+03 | 1.850347E+04 | -1.744126E+05 | 1.025588E+06 | -3.668534E+06 |
| 2 | -5.074263 | -3.280016E-02 | 9.344954E-02 | -1.476299E+00 | 7.31961E+00 | -6.368328E+00 | -4.174505E+01 | 7.574769E+01 |
| 3 | -0.5079854 | -9.694687E-02 | -2.529624E-01 | 4.55289E-01 | 1.539874E+00 | -4.85352E+00 | 4.516861E+00 | -1.195773E+00 |
| 4 | -28.14922 | -3.594178E+00 | 2.268177E+01 | -1.184575E+02 | 4.698346E+02 | -1.217379E+03 | 2.177439E+03 | -2.819181E+03 |
| 5 | -0.8585184 | 8.702258E-01 | -2.08201E+00 | 7.933272E+00 | -1.400856E+01 | 1.228722E+01 | -4.571329E+00 | 3.550937E-01 |
| 6 | -0.6971269 | 1.300003E-01 | -5.588734E-02 | 4.763078E-01 | -1.945844E-01 | -3.58366E-01 | 3.414383E-01 | -7.841846E-02 |
| 7 | -7.542044 | 1.291371E-02 | -7.771714E-02 | -4.957582E-02 | 1.965625E-01 | -2.049377E-01 | 9.627247E-02 | -1.772355E-02 |
| 8 | -0.7130575 | 3.206024E-02 | -1.400937E-01 | 1.12769E-01 | -5.295364E-02 | 1.445973E-02 | -2.102671E-03 | 1.205817E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 7.304623E+06 | -6.210357E+06 |
| 2 | -3.773985E+04 | 2.208059E+04 |
| 3 | 3.720423E+05 | -2.373458E+05 |
| 4 | 2.459359E+03 | -1.06762E+03 |
| 5 | 3.597368E-01 | -4.002018E-02 |
| 6 | 2.157538E-02 | -2.151959E-03 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.39635 | mm | 0.00959 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.712 | mm | 0.0137 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.571 | mm | 0.0206 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.204 | mm | 0.0336 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
