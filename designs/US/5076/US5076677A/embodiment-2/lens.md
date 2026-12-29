# Zoom lens, 8 elements, 28.8 to 68.5 mm, f/3.59 to 4.6

- lens: US5076677A/embodiment-2
- source: US5076677A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 68.5
- f_number: 3.59 to 4.6
- half_field_deg: 38.1 to 17.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 8 elements and one aspheric
surface. The focal length is 28.8 to 68.5 mm at f/3.59 to 4.6, with a half field of 38.1 to 17.4
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 | d17 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.59 | 38.1 | 42.5393 | -0.4 | 42.8064 |
| 2 | 50 | not given | not given | 13.1725 | 3.5 | 55.4884 |
| 3 | 68.5 | 4.6 | 17.4 | 2.3981 | 8.5 | 64.9585 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 217.876 | 1.8 | 1.77279 / 49.44 | element 1 |
| 2 | 21.586 | 4.2 | air |  |
| 3 | 44.537 | 2 | 1.50137 / 56.4 | element 2, asphere |
| 4 | 25.582 | 4.6 | air |  |
| 5 | 32.9 | 5.4 | 1.68893 / 31.07 | element 3 |
| 6 | 159.67 | d6 | air |  |
| 7 | infinity | 0.75 | air | stop |
| 8 | 52.307 | 3.5 | 1.51835 / 60.23 | element 4 |
| 9 | -148.409 | 0.1 | air |  |
| 10 | 30.298 | 3.3 | 1.48749 / 70.45 | element 5 |
| 11 | 139.595 | 0.1 | air |  |
| 12 | 21.609 | 5.6 | 1.48749 / 70.41 | element 6 |
| 13 | -71.975 | 7 | 1.80384 / 33.92 | element 7 |
| 14 | 17.128 | 2.3 | air |  |
| 15 | -262.251 | 2.65 | 1.57501 / 41.42 | element 8 |
| 16 | -29.016 | d16 | air |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.081E-05 | 1.799E-08 | -1.437E-11 | 1.618E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 68.5 | mm | 0.274 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
