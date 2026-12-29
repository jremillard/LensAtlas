# Zoom lens, 10 elements, 30.801 to 78.504 mm, f/4.1 to 10.4

- lens: US5144489A/embodiment-5
- source: US5144489A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.801 to 78.504
- f_number: 4.1 to 10.4
- half_field_deg: 34.3 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact wide-angle zoom lens". It has 10 elements
and one aspheric surface. The focal length is 30.801 to 78.504 mm at f/4.1 to 10.4, with a half
field of 34.3 to 15.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.23 behind surface 10, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 30.8006 | 4.1 | 34.3 | 12.0097 | 3.99025 |
| 2 | 50.0015 | not given | not given | 5.2988 | 22.057198 |
| 3 | 78.5039 | 10.4 | 15.5 | 1.3903 | 48.882258 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.7 | 3.3 | 1.6172 / 54 | element 1 |
| 2 | 41.685 | 2.6 | air |  |
| 3 | -31.923 | 2 | 1.84042 / 43.3 | element 2 |
| 4 | 12.161 | 8.6 | 1.58144 / 40.7 | element 3 |
| 5 | -41.581 | 0.6 | air |  |
| 6 | 27.721 | 2.4 | 1.65844 / 50.8 | element 4 |
| 7 | infinity | 0.5 | air |  |
| 8 | infinity | 3.6 | 1.54739 / 53.5 | element 5 |
| 9 | -11.053 | 1.7 | 1.86074 / 23 | element 6 |
| 10 | -17.203 | 2.46 | air |  |
| 11 | infinity | 1.2 | 1.75692 / 31.6 | element 7 |
| 12 | -99.156 | d12 | air |  |
| 13 | -20.2 | 3.3 | 1.80218 / 44.7 | element 8 |
| 14 | -13.351 | 2.5 | air |  |
| 15 | -12.371 | 1.2 | 1.78797 / 47.5 | element 9 |
| 16 | -26.547 | 3.1 | air |  |
| 17 | -13.814 | 1.3 | 1.62041 / 60.1 | element 10 |
| 18 | -56.3 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | -3.123E-06 | 7.469E-08 | -5.197E-10 | 9.731E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.8006 | mm | 0.123 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.9843 | mm | 0.0159 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 50.0015 | mm | 0.2 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.0427 | mm | 0.0882 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 78.5039 | mm | 0.314 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.8491 | mm | 0.195 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies between the front and the rear part of the first lens
  group.
