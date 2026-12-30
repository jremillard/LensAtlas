# Zoom lens, 12 elements, 11.02 to 33.07 mm, f/2.82 to 3.12

- lens: US6124983A/embodiment-3
- source: US6124983A
- example: TABLES 5 and 6 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 11.02 to 33.07
- f_number: 2.82 to 3.12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 12 elements and 2
aspheric surfaces. The focal length is 11.02 to 33.07 mm at f/2.82 to 3.12. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d15 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 11.02 | 2.82 | 1 | 17.83 | 7.75 | 0 | 13.43833 |
| 2 | 33.07 | 3.12 | 16.46 | 2.37 | 3.36 | 4.39 | 13.44285 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 152.259 | 1.5 | 1.834 / 37.1 | element 1 |
| 2 | 27.452 | 6.54 | 1.5168 / 64.2 | element 2 |
| 3 | -103.92 | 0.73 | air |  |
| 4 | 24.812 | 3.63 | 1.71299 / 53.8 | element 3 |
| 5 | 104.425 | d5 | air |  |
| 6 | 167.565 | 1 | 1.834 / 37.1 | element 4 |
| 7 | 11.103 | 2.89 | air |  |
| 8 | -27.301 | 2 | 1.51823 / 58.9 | element 5 |
| 9 | 12.827 | 2.75 | 1.84665 / 23.8 | element 6 |
| 10 | 57.252 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 18.8679 | 2 | 1.8061 / 40.7 | element 7, asphere |
| 13 | -78.097 | 1.2 | air |  |
| 14 | -26.432 | 2.3 | 1.59551 / 39.2 | element 8 |
| 15 | 72.996 | d15 | air |  |
| 16 | -38.436 | 0.7 | 1.84665 / 23.8 | element 9 |
| 17 | 27.541 | 2.65 | 1.71299 / 53.8 | element 10 |
| 18 | -23.174 | 0.15 | air |  |
| 19 | 27.4725 | 2.02 | 1.5938 / 61.4 | element 11, asphere |
| 20 | -36.652 | d20 | air |  |
| 21 | infinity | 13.9 | 1.5168 / 64.2 | element 12 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 2.8486355 | -5.617542E-05 | -1.255617E-06 | 2.810235E-08 | -2.853359E-10 |
| 19 | -0.9237963 | -3.227885E-05 | 2.371482E-07 | -1.28565E-08 | 1.880998E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.02 | mm | 0.0441 | printed | TABLES 5 and 6 in text.md |
| f_2 | focal length | position 2 | 33.07 | mm | 0.132 | printed | TABLES 5 and 6 in text.md |
| fg2 | focal length of lens group 2, surfaces 6 to 10, divided by the root of the shortest times the longest focal length |  | -0.66 |  | 0.0053 | printed | condition values of embodiment 3 in text.md |
| fg3 | focal length of lens group 3, surfaces 12 to 15, divided by the root of the shortest times the longest focal length |  | 2.03 |  | 0.016 | printed | condition values of embodiment 3 in text.md |
| fg4 | focal length of lens group 4, surfaces 16 to 20, divided by the root of the shortest times the longest focal length |  | 1.18 |  | 0.0094 | printed | condition values of embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric surfaces 12 and 19 are printed with the curvature C (four decimals); the radius here
  is 1/C.
- The number K of the patent is 1 + the usual conic constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Corrected on 2026-12-30: the Abbe number of surface 17 is 53.8, not 23.8. The patent prints 23.8.
  The other lenses of this patent print 53.8 for the same index. Of 182 patents in LensAtlas with
  this index, 181 print an Abbe number within 0.25 of 53.8. The focus for blue and red light (486
  and 656 nm) then differs by 0.41 % of the focal length instead of 6.6 %.
