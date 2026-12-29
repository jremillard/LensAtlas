# Zoom lens, 8 elements, 24.7 to 48.5 mm, f/4.1

- lens: US5329402A/embodiment-3
- source: US5329402A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 48.5
- f_number: 4.1
- half_field_deg: 42.25 to 24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 8 elements and one
aspheric surface. The focal length is 24.7 to 48.5 mm at f/4.1, with a half field of 42.25 to 24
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
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d16 |
|---|---|---|---|---|---|---|
| 1 | 24.7 | 4.1 | 42.25 | 18.3776 | 0.318 | 39.245 |
| 2 | 35 | 4.1 | not given | 7.6546 | 4.418 | 45.4448 |
| 3 | 48.5 | 4.1 | 24 | 0.497 | 8.418 | 54.9444 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.902 | 1.7 | 1.64 / 60 | element 1 |
| 2 | 13.353 | 7 | air |  |
| 3 | 86.696 | 1.6 | 1.713 / 53.9 | element 2, asphere |
| 4 | 28.24 | 4.38 | air |  |
| 5 | 24.798 | 2.7 | 1.80458 / 25.5 | element 3 |
| 6 | 44.272 | d6 | air |  |
| 7 | 42.509 | 3.5 | 1.66755 / 42 | element 4 |
| 8 | -105.336 | 2.8 | air |  |
| 9 | 22.287 | 5 | 1.6968 / 55.6 | element 5 |
| 10 | -58.354 | 0.4 | air |  |
| 11 | -38.206 | 6.5 | 1.86074 / 23 | element 6 |
| 12 | 21.49 | 0.82 | air |  |
| 13 | 60.807 | 1 | 1.84042 / 43.3 | element 7 |
| 14 | 16.783 | 5 | 1.59507 / 35.5 | element 8 |
| 15 | -20.535 | d15 | air |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.245 | 4.71396E-07 | -7.8795E-08 | 6.36924E-10 | -3.04615E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Surface 16 is the fixed diameter stop behind the second lens group, which only takes away marginal
  rays. The aperture stop is drawn, but its place is not told.
