# Zoom lens, 7 elements, 28.388 to 54.876 mm, f/4 to 7.7

- lens: US5633760A/embodiment-7
- source: US5633760A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.388 to 54.876
- f_number: 4 to 7.7
- half_field_deg: 38.2 to 22.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 7 elements and 3 aspheric
surfaces. The focal length is 28.388 to 54.876 mm at f/4 to 7.7, with a half field of 38.2 to 22.05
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
| 1 | 28.3883 | 4 | 38.2 | 12.6392 | 6.736872 |
| 2 | 40.1897 | not given | not given | 6.7872 | 20.561121 |
| 3 | 54.876 | 7.7 | 22.05 | 3.0198 | 37.764869 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -76.5278 | 1.507 | 1.7424 / 49.4 | element 1, asphere |
| 2 | 40.2179 | 3.0139 | air | asphere |
| 3 | 25.7127 | 3.3907 | 1.66755 / 42 | element 2 |
| 4 | -29.2007 | 1.0046 | air |  |
| 5 | -12.1866 | 1.507 | 1.80384 / 33.9 | element 3 |
| 6 | 18.278 | 3.3907 | 1.57501 / 41.4 | element 4 |
| 7 | -14.0414 | 0.2512 | air |  |
| 8 | 42.8368 | 2.7628 | 1.5186 / 69.9 | element 5 |
| 9 | -16.1793 | 1.5463 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -27.9881 | 3.0139 | 1.7424 / 49.4 | element 6, asphere |
| 12 | -20.3641 | 5.2744 | air |  |
| 13 | -10.6593 | 1.507 | 1.67003 / 47.1 | element 7 |
| 14 | -60.2907 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.602E-07 | 2.475E-08 | 1.399E-10 | 9.289E-14 |
| 2 | 7.823 | 2.947E-05 | -7.058E-08 | 3.026E-09 | -6.801E-11 |
| 11 | -0.4726 | 2.817E-05 | 3.224E-07 | -4.034E-09 | 4.582E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.3883 | mm | 0.114 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 40.1897 | mm | 0.161 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 54.876 | mm | 0.22 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
