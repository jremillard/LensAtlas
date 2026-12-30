# Zoom lens, 7 elements, 3.05 to 7.9 mm, f/2

- lens: US6762887B2/embodiment-1
- source: US6762887B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.05 to 7.9
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle zoom lens". It has 7
elements and 2 aspheric surfaces. The focal length is 3.05 to 7.9 mm at f/2. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d17 |
|---|---|---|---|---|---|---|
| 1 | 3.05 | 2 | not given | 9.942 | 7.54 | 3.320646 |
| 2 | 5.33 | not given | not given | 2.642 | 4.289 | 6.572595 |
| 3 | 7.9 | not given | not given | 1.725 | 0.624 | 10.238254 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.735 | 1 | 1.83932 / 36.9 | element 1 |
| 2 | 5.948 | 3.95 | air |  |
| 3 | -15.318 | 0.8 | 1.74678 / 49.1 | element 2 |
| 4 | 15.318 | 0.75 | air |  |
| 5 | 15.689 | 2.92 | 1.85504 / 23.6 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 10.978 | 4.9 | 1.73234 / 54.4 | element 4 |
| 9 | infinity | 0.53 | air |  |
| 10 | 12.34 | 2.66 | 1.57486 / 57.5 | element 5, asphere |
| 11 | -32.792 | 0.19 | air | asphere |
| 12 | -40.095 | 0.86 | 1.85504 / 23.6 | element 6 |
| 13 | 9.395 | 0.56 | air |  |
| 14 | 13.27 | 4.03 | 1.71615 / 53.6 | element 7 |
| 15 | -13.27 | 1 | air |  |
| 16 | infinity | 5 | 1.51825 / 63.9 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 1.3710183 | -3.372856E-04 | 5.229652E-06 | -4.895832E-07 | 5.138015E-09 |
| 11 | -123.0702273 | 3.418267E-05 | 8.67364E-06 | -4.641317E-07 | 5.677795E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.05 | mm | 0.0122 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 5.33 | mm | 0.0213 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 7.9 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
