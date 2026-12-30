# Miniature camera lens, 6 elements, 3.966 mm, f/2

- lens: US10551594B2/embodiment-2
- source: US10551594B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.966
- f_number: 2
- half_field_deg: 41.53
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.966 mm at f/2, with a half field of 41.53
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.265 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.53 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.799 | 0.345 | 1.6547 / 56.3 | element 1, asphere |
| 2 | 2.22 | 0.157 | air | asphere |
| 3 | 2.723 | 0.426 | 1.514 / 56.8 | element 2, asphere |
| 4 | 5.724 | 0.314 | air | asphere |
| 5 | 162.738 | 0.201 | 2.0936 / 20.5 | element 3, asphere |
| 6 | 162.633 | 0.28 | air | asphere |
| 7 | -2.797 | 0.497 | 2.0067 / 50.88 | element 4, asphere |
| 8 | -1.547 | 0.086 | air | asphere |
| 9 | -1.632 | 0.248 | 1.614 / 25.6 | element 5, asphere |
| 10 | -12.197 | 0.318 | air | asphere |
| 11 | 1.758 | 0.812 | 1.5082 / 30.89 | element 6, asphere |
| 12 | 2.066151 | 0.766 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.4679E-01 | -0.017065373 | 0.00560866 | -0.012189906 | 0.012873564 | -0.010146545 | 0.002961871 | -0.000474458 |
| 2 | 2.0045E-01 | -0.030851337 | -0.002620374 | 0.006167964 | -0.00318741 | -0.01409912 | 0.008095381 | -0.0013635 |
| 3 | -7.3923E+00 | 0.00397757 | -0.041898159 | 0.004093773 | 0.035611499 | -0.073329804 | 0.032478211 | -0.002848081 |
| 4 | 1.0731E+01 | -0.053338848 | -0.034055255 | -0.038093609 | 0.058919045 | -0.067712198 | 0.027418049 | -0.001586218 |
| 5 | -6.2405E+05 | -0.076328364 | -0.038476621 | -0.06296892 | -0.008144922 | 0.028335177 | 0.004048542 | -0.001921836 |
| 6 | 1.5489E+04 | -0.056239188 | 0.036913632 | -0.14130833 | 0.15285362 | -0.087024958 | 0.021011508 | -9.962E-05 |
| 7 | 3.1773E+00 | -0.045989351 | 0.057572366 | 0.078546009 | -0.056155537 | -0.012181788 | 0.020409725 | -0.004467725 |
| 8 | -3.4359E-01 | 0.017629915 | -0.035616404 | 0.060908764 | -0.037151685 | 0.017895711 | -0.002951099 | -3.64591E-05 |
| 9 | -7.0199E+00 | 0.02218295 | -0.20002816 | 0.36188294 | -0.43023355 | 0.30196586 | -0.11163558 | 0.016767186 |
| 10 | -1.1801E+01 | -0.15901181 | 0.23710253 | -0.25793409 | 0.17127768 | -0.063740415 | 1.24E-02 | -9.86E-04 |
| 11 | -1.3129E+01 | -0.15901181 | 0.031236768 | -0.002266057 | -0.000271613 | 1.44E-05 | 7.66E-06 | -7.22E-07 |
| 12 | -6.5177E+00 | -0.10649673 | 0.016622511 | -0.002963044 | 0.000318852 | -1.77E-05 | 4.01E-07 | -5.82E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.966 | mm | 0.0159 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Some aspheric terms were missing or misread in the file. All are now those of the patent.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.15901181), so one of the two was probably copied by mistake. With the printed numbers rays off
  the axis do not meet in a sharp point. The other lenses of this applicant from the same time have
  the same fault. The number is as printed.
