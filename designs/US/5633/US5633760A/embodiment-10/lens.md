# Zoom lens, 7 elements, 28.379 to 54.868 mm, f/4.1 to 7.9

- lens: US5633760A/embodiment-10
- source: US5633760A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.379 to 54.868
- f_number: 4.1 to 7.9
- half_field_deg: 38.3 to 22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 7 elements and 2 aspheric
surfaces. The focal length is 28.379 to 54.868 mm at f/4.1 to 7.9, with a half field of 38.3 to 22
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 28.3789 | 4.1 | 38.3 | 13.2148 | 6.713098 |
| 2 | 40.2433 | not given | not given | 7.2156 | 20.618297 |
| 3 | 54.8684 | 7.9 | 22 | 3.3907 | 37.759146 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -43.6157 | 1.2558 | 1.65844 / 50.8 | element 1 |
| 2 | 19.3378 | 0.6279 | air |  |
| 3 | 20.0046 | 3.7674 | 1.73077 / 40.5 | element 2, asphere |
| 4 | 22.2298 | 0.3139 | air |  |
| 5 | 29.6533 | 4.6465 | 1.72342 / 38 | element 3 |
| 6 | 15.9814 | 3.2651 | 1.48749 / 70.2 | element 4 |
| 7 | -34.9077 | 0.1256 | air |  |
| 8 | 35.1275 | 2.6372 | 1.48749 / 70.2 | element 5 |
| 9 | -12.4333 | 1.5069 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -31.9573 | 3.3907 | 1.7424 / 49.4 | element 6, asphere |
| 12 | -21.7329 | 4.8348 | air |  |
| 13 | -10.4768 | 1.2558 | 1.62041 / 60.3 | element 7 |
| 14 | -85.4225 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -2.345 | -8.849E-05 | -8.754E-07 | -5.813E-09 | -1.178E-10 |
| 11 | 0.967 | 3.937E-05 | 1.769E-07 | -5.888E-10 | 2.974E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.3789 | mm | 0.114 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 40.2433 | mm | 0.161 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 54.8684 | mm | 0.219 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
