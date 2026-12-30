# Miniature camera lens, 6 elements, 4.113 mm, f/2

- lens: US10656379B2/embodiment-2
- source: US10656379B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.113
- f_number: 2
- half_field_deg: 40.495
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.113 mm at f/2, with a half field of
40.495 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.273 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.495 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.94 | 0.352 | 2.1271 / 56.3 | element 1, asphere |
| 2 | 2.31 | 0.286 | air | asphere |
| 3 | 3.727 | 0.447 | 1.514 / 56.8 | element 2, asphere |
| 4 | 12.601 | 0.227 | air | asphere |
| 5 | -1465.937 | 0.269 | 1.6035 / 20.5 | element 3, asphere |
| 6 | -188.562 | 0.144 | air | asphere |
| 7 | -3.759 | 0.653 | 1.53 / 57.55 | element 4, asphere |
| 8 | -1.655 | 0.057 | air | asphere |
| 9 | -1.723 | 0.249 | 2.0931 / 25.6 | element 5, asphere |
| 10 | -3.829 | 0.238 | air | asphere |
| 11 | 1.559 | 1.014 | 1.6851 / 35.99 | element 6, asphere |
| 12 | 1.78039 | 0.636 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.615 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.51492 | -0.009074004 | 0.008977251 | -0.013806402 | 0.014392106 | -0.009328232 | 0.002825583 | -2.13605E-04 |
| 2 | 1.3263 | -0.014488766 | -0.001597668 | 7.29769E-04 | -1.64232E-04 | -0.008986228 | 0.007221664 | -0.002223593 |
| 3 | -20.308 | 0.00543788 | -0.046515502 | -0.002768063 | 0.032529305 | -0.068120273 | 0.031808479 | -0.002657476 |
| 4 | -0.21127 | -0.070333113 | -0.030646663 | -0.041745019 | 0.055953429 | -0.061438286 | 0.034588791 | -0.005766492 |
| 5 | -9.8817E+39 | -0.064816432 | -0.051189314 | -0.034091797 | -0.007636385 | 0.023949605 | 0.001874669 | -0.002692734 |
| 6 | -6.8858E+05 | -0.01594747 | 0.052411995 | -0.1448793 | 0.15618614 | -0.097257663 | 0.023779202 | 0.001272387 |
| 7 | 6.8662 | -0.02007256 | 0.044767783 | 0.056646003 | -0.059096273 | -0.009246291 | 0.023043937 | -0.004682213 |
| 8 | -0.27206 | 0.004061225 | -0.040269875 | 0.064983598 | -0.038293587 | 0.015908947 | -0.003093508 | 1.42693E-04 |
| 9 | -4.5835 | 0.009112154 | -0.17818633 | 0.3653334 | -0.43092886 | 0.2996083 | -0.11088229 | 0.01647973 |
| 10 | 0.30858 | -0.15789577 | 0.24907967 | -0.25881557 | 0.17081812 | -0.064028395 | 0.0124 | -9.5E-04 |
| 11 | -10.12 | -0.15789577 | 0.027227711 | -0.001825282 | -2.18003E-04 | 1.66E-05 | 4.77E-06 | -5.51E-07 |
| 12 | -4.6871 | -0.10553762 | 0.017052899 | -0.002938143 | 2.91744E-04 | -1.54E-05 | 4.9E-07 | -1.7E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.113 | mm | 0.0165 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.15789577), so one of the two was probably copied by mistake. With the printed numbers rays off
  the axis do not meet in a sharp point. The other lenses of this applicant from the same time have
  the same fault. The number is as printed.
