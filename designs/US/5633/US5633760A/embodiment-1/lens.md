# Zoom lens, 7 elements, 28.381 to 54.88 mm, f/4.1 to 8

- lens: US5633760A/embodiment-1
- source: US5633760A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.381 to 54.88
- f_number: 4.1 to 8
- half_field_deg: 38.05 to 22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 7 elements and 2 aspheric
surfaces. The focal length is 28.381 to 54.88 mm at f/4.1 to 8, with a half field of 38.05 to 22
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
| 1 | 28.3813 | 4.1 | 38.05 | 12.3785 | 7.004303 |
| 2 | 40.1841 | not given | not given | 6.7141 | 20.55638 |
| 3 | 54.8801 | 8 | 22 | 3.0667 | 37.430303 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -56.7375 | 1.507 | 1.7433 / 49.3 | element 1 |
| 2 | 46.9891 | 4.2069 | air | asphere |
| 3 | 21.5348 | 3.3907 | 1.62588 / 35.7 | element 2 |
| 4 | -27.3792 | 0.6907 | air |  |
| 5 | -14.752 | 2.0721 | 1.72342 / 37.9 | element 3 |
| 6 | 11.5089 | 3.3907 | 1.56883 / 56.1 | element 4 |
| 7 | -21.2932 | 0.1256 | air |  |
| 8 | 35.8644 | 2.7628 | 1.48749 / 70.4 | element 5 |
| 9 | -16.1165 | 1.507 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -31.3517 | 3.3907 | 1.7433 / 49.3 | element 6, asphere |
| 12 | -20.9159 | 4.6465 | air |  |
| 13 | -10.319 | 1.2558 | 1.6516 / 58.5 | element 7 |
| 14 | -76.0103 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.23 | 4.272E-05 | -1.438E-07 | 3.567E-09 | -3.526E-11 |
| 11 | 0.63 | 3.601E-05 | 2.905E-07 | -2.725E-09 | 4.734E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.3813 | mm | 0.114 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 40.1841 | mm | 0.161 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 54.8801 | mm | 0.22 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
