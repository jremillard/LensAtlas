# Zoom lens, 11 elements, 6 to 48 mm, f/2.51

- lens: US5659426A/embodiment-1
- source: US5659426A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 48
- f_number: 2.51
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 11 elements and 4 aspheric
surfaces. The focal length is 6 to 48 mm at f/2.51. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6 | not given | not given | 0.61482 | 16.8779 | 4.86976 | 6.12785 |
| 2 | 30 | not given | not given | 11.8729 | 5.61982 | 8.04957 | 2.94803 |
| 3 | 48 | 2.51 | not given | 14.06786 | 3.42486 | 4.09546 | 6.90214 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.94143 | 1 | 1.85504 / 23.83 | element 1 |
| 2 | 22.01467 | 3.8 | 1.642544 / 60.03 | element 2 |
| 3 | -69.97295 | 0.1 | air |  |
| 4 | 14.75249 | 2.1 | 1.776511 / 49.45 | element 3 |
| 5 | 23.21524 | d5 | air |  |
| 6 | 24.12819 | 0.9 | 1.80832 / 46.5 | element 4 |
| 7 | 5.86273 | 2.2 | air |  |
| 8 | -7.2353 | 0.9 | 1.751509 / 52.3 | element 5 |
| 9 | 8.64659 | 2.2 | 1.85504 / 23.83 | element 6 |
| 10 | -43.46206 | d10 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | -120.73781 | 2.2 | 1.57125 / 56.04 | element 7, asphere |
| 13 | -16.62767 | 0.1 | air | asphere |
| 14 | 17.30747 | 4.8 | 1.54344 / 47.2 | element 8 |
| 15 | -9.43606 | 1 | 1.85504 / 23.83 | element 9 |
| 16 | -14.6362 | d16 | air |  |
| 17 | -29.78563 | 1 | 1.8393 / 37.34 | element 10 |
| 18 | 31.12567 | d18 | air |  |
| 19 | 37.46728 | 3 | 1.51872 / 64.2 | element 11, asphere |
| 20 | -9.91911 | 5 | air | asphere |
| 21 | infinity | 4.52 | 1.54622 / 70.7 |  |
| 22 | infinity | 1.65 | 1.51872 / 64.2 |  |
| 23 | infinity | 0.80026 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -4.4585E-05 | -5.5274E-07 | 7.8809E-09 | 1E-20 |
| 13 | 0 | 2.3647E-05 | 2.0864E-07 | -7.4683E-09 | 1E-20 |
| 19 | 0 | -1.5257E-04 | 8.0617E-07 | 1.3478E-07 | 1E-20 |
| 20 | 0 | 1.2023E-04 | 2.4274E-06 | 1.0051E-07 | 1E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 48 | mm | 0.192 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: The text says that the refractive index is at the e line.
