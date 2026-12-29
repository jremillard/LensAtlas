# Zoom lens, 9 elements, 30.8 to 78.504 mm, f/4.1 to 10.4

- lens: US5144489A/embodiment-7
- source: US5144489A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.8 to 78.504
- f_number: 4.1 to 10.4
- half_field_deg: 34.3 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact wide-angle zoom lens". It has 9 elements
and one aspheric surface. The focal length is 30.8 to 78.504 mm at f/4.1 to 10.4, with a half field
of 34.3 to 15.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.32 behind surface 9, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d17 |
|---|---|---|---|---|---|
| 1 | 30.8005 | 4.1 | 34.3 | 12.1245 | 3.744334 |
| 2 | 50.0015 | not given | not given | 5.4136 | 21.818377 |
| 3 | 78.5045 | 10.4 | 15.5 | 1.5051 | 48.666152 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.145 | 2 | 1.59507 / 35.5 | element 1 |
| 2 | 40.876 | 2.7 | air |  |
| 3 | -22.461 | 6.5 | 1.84042 / 43.3 | element 2 |
| 4 | 64.158 | 0.2 | air |  |
| 5 | 17.452 | 2 | 1.79631 / 40.9 | element 3 |
| 6 | 9.525 | 6.8 | 1.53996 / 59.7 | element 4 |
| 7 | -23.454 | 0.2 | air |  |
| 8 | 22.073 | 2 | 1.5186 / 69.9 | element 5 |
| 9 | -284.716 | 2.64 | air |  |
| 10 | infinity | 1.2 | 1.53172 / 49 | element 6 |
| 11 | -69.655 | d11 | air |  |
| 12 | -22.439 | 3.3 | 1.79668 / 45.4 | element 7 |
| 13 | -13.502 | 2.5 | air |  |
| 14 | -11.699 | 1.2 | 1.78797 / 47.5 | element 8 |
| 15 | -34.604 | 3.1 | air |  |
| 16 | -15.949 | 1.3 | 1.62041 / 60.1 | element 9 |
| 17 | -50.276 | d17 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -1.638E-06 | 7.088E-08 | -3.773E-10 | 4.873E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.8005 | mm | 0.123 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.7369 | mm | 0.0154 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 50.0015 | mm | 0.2 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.7953 | mm | 0.0872 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 78.5045 | mm | 0.314 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.6021 | mm | 0.194 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies between the front and the rear part of the first lens
  group.
