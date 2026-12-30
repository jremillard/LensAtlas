# Miniature camera lens, 6 elements, 4.176 mm, f/2

- lens: US10802247B2/embodiment-1
- source: US10802247B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.176
- f_number: 2
- half_field_deg: 40.065
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.176 mm at f/2, with a half field of
40.065 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.304 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.065 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.857 | 0.41 | 1.6955 / 56.3 | element 1, asphere |
| 2 | 2.674 | 0.267 | air | asphere |
| 3 | 3.497 | 0.412 | 1.514 / 56.8 | element 2, asphere |
| 4 | 6.768 | 0.27 | air | asphere |
| 5 | -1401.035 | 0.264 | 1.6713 / 20.5 | element 3, asphere |
| 6 | -398.688 | 0.205 | air | asphere |
| 7 | -3.013 | 0.556 | 1.7057 / 56.55 | element 4, asphere |
| 8 | -1.634 | 0.079 | air | asphere |
| 9 | -1.494 | 0.25 | 1.614 / 25.6 | element 5, asphere |
| 10 | -4.131 | 0.278 | air | asphere |
| 11 | 1.64 | 1.01 | 1.5045 / 34.86 | element 6, asphere |
| 12 | 1.7 | 0.649 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.634 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.54078 | -0.0096938 | 0.008457881 | -0.012302508 | 0.013523793 | -0.009623513 | 0.003240912 | -3.68274E-04 |
| 2 | 0.91616 | -0.008893128 | -9.99652E-04 | 0.003735804 | -7.45652E-04 | -0.008418116 | 0.006681433 | -0.002421881 |
| 3 | -17.967 | 0.01124694 | -0.044306821 | -8.47593E-04 | 0.035175134 | -0.064817831 | 0.031550261 | -0.004776326 |
| 4 | 7.543 | -0.056006192 | -0.036379108 | -0.032550417 | 0.05433468 | -0.061038304 | 0.024949639 | -7.50386E-04 |
| 5 | -2.4787E+19 | -0.076166436 | -0.042869981 | -0.0538867 | -0.005646528 | 0.026241696 | 0.003074222 | -0.002476567 |
| 6 | -1.2892E+09 | -0.04355933 | 0.048645288 | -0.14222754 | 0.14968923 | -0.087556653 | 0.020970591 | 9.17714E-04 |
| 7 | 3.8846 | -0.031832295 | 0.036036259 | 0.066881457 | -0.05699109 | -0.011411163 | 0.02199283 | -0.004206309 |
| 8 | -0.27281 | 0.010056991 | -0.038003692 | 0.055307509 | -0.037082128 | 0.016048925 | -0.002528516 | 1.56128E-04 |
| 9 | -4.9667 | 0.019229968 | -0.19039434 | 0.36392416 | -0.43517457 | 0.30379244 | -0.11049303 | 0.016026038 |
| 10 | -3.8506 | -0.15740573 | 0.24317777 | -0.25675788 | 0.17089941 | -0.063925219 | 0.0123 | -9.65E-04 |
| 11 | -9.8414 | -0.15740573 | 0.0310066 | -0.002022737 | -2.74617E-04 | 1.14E-05 | 7.23E-06 | -6.53E-07 |
| 12 | -3.6329 | -0.11240693 | 0.016959929 | -0.002943254 | 3.05333E-04 | -1.68E-05 | 4.46E-07 | -8.72E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.176 | mm | 0.0167 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.15740573), so one of the two was probably copied by mistake. With the printed numbers rays off
  the axis do not meet in a sharp point. The other lenses of this applicant from the same time have
  the same fault. The number is as printed.
