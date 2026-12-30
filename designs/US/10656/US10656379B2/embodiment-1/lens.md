# Miniature camera lens, 6 elements, 4.183 mm, f/2

- lens: US10656379B2/embodiment-1
- source: US10656379B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.183
- f_number: 2
- half_field_deg: 40.015
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.183 mm at f/2, with a half field of
40.015 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.015 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.866 | 0.42 | 1.7458 / 56.3 | element 1, asphere |
| 2 | 2.513 | 0.252 | air | asphere |
| 3 | 3.401 | 0.403 | 1.514 / 56.8 | element 2, asphere |
| 4 | 8.056 | 0.282 | air | asphere |
| 5 | -1584.254 | 0.266 | 1.5807 / 20 | element 3, asphere |
| 6 | -1584.151 | 0.161 | air | asphere |
| 7 | -3.175 | 0.64 | 1.53 / 56.42 | element 4, asphere |
| 8 | -1.478 | 0.049 | air | asphere |
| 9 | -1.455 | 0.259 | 1.707 / 25.6 | element 5, asphere |
| 10 | -4.283 | 0.197 | air | asphere |
| 11 | 1.597 | 1.002 | 1.6886 / 37.91 | element 6, asphere |
| 12 | 1.756 | 0.691 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.668 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.0693E-01 | -0.011225967 | 0.008275544 | -0.011638098 | 0.013597078 | -0.009959411 | 0.003211763 | -0.000228566 |
| 2 | 1.1965E+00 | -0.017917688 | -0.000693927 | 0.002010762 | 8.97599E-05 | -0.009677745 | 0.00701961 | -0.002500364 |
| 3 | -1.7360E+01 | 0.003542657 | -0.048329598 | -0.002882794 | 0.033672524 | -0.066939491 | 0.031855171 | -0.002905604 |
| 4 | 8.1405E+00 | -0.06266171 | -0.032962073 | -0.035914999 | 0.056165886 | -0.065600252 | 0.033496522 | -0.004012621 |
| 5 | -3.8827E+39 | -0.073173783 | -0.048310214 | -0.048471481 | -0.007110659 | 0.024158409 | 0.002714519 | -0.002530861 |
| 6 | -7.3967E+07 | -0.032490115 | 0.050352434 | -0.14868942 | 0.16068409 | -0.095065845 | 0.022768551 | 0.000557078 |
| 7 | 4.3773E+00 | -0.034664225 | 0.044423806 | 0.063383247 | -0.054839959 | -0.010786422 | 0.022454412 | -0.004861871 |
| 8 | -3.5980E-01 | 0.008732878 | -0.040930683 | 0.059748774 | -0.03640046 | 0.016734178 | -0.002851292 | 0.000119633 |
| 9 | -7.1048E+00 | 0.000329086 | -0.18704355 | 0.37058621 | -0.43324906 | 0.29995841 | -0.11032396 | 0.01631166 |
| 10 | 1.5105E-01 | -0.15593672 | 0.24229187 | -0.25813956 | 0.17175779 | -0.064025755 | 1.23E-02 | -9.60E-04 |
| 11 | -1.0947E+01 | -0.15593672 | 0.028249781 | -0.001905793 | -0.000237234 | 1.57E-05 | 5.14E-06 | -5.04E-07 |
| 12 | -5.3218E+00 | -0.10511044 | 0.016127567 | -0.002901687 | 0.000313051 | -1.81E-05 | 4.82E-07 | -7.03E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.183 | mm | 0.0167 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The file had the table of inflection points as aspheric terms. The terms are now those of the
  coefficient table.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.15593672), so one of the two was probably copied by mistake. With the printed numbers rays off
  the axis do not meet in a sharp point. The other lenses of this applicant from the same time have
  the same fault. The number is as printed.
