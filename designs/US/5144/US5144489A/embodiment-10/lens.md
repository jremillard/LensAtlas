# Zoom lens, 11 elements, 30.8 to 78.5 mm, f/4.1 to 10.4

- lens: US5144489A/embodiment-10
- source: US5144489A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.8 to 78.5
- f_number: 4.1 to 10.4
- half_field_deg: 34.5 to 15.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact wide-angle zoom lens". It has 11 elements
and one aspheric surface. The focal length is 30.8 to 78.5 mm at f/4.1 to 10.4, with a half field of
34.5 to 15.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.97 behind surface 10, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d19 |
|---|---|---|---|---|---|
| 1 | 30.8002 | 4.1 | 34.5 | 12.8119 | 4.083623 |
| 2 | 50 | not given | not given | 6.1311 | 22.255488 |
| 3 | 78.5001 | 10.4 | 15.45 | 2.2401 | 49.233708 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.505 | 3 | 1.51454 / 54.6 | element 1 |
| 2 | 46.724 | 2.1 | air |  |
| 3 | -23.63 | 1.6 | 1.80411 / 46.5 | element 2 |
| 4 | 218.298 | 2 | air |  |
| 5 | -98.99 | 1.1 | 1.78797 / 47.5 | element 3 |
| 6 | 10.13 | 4.1 | 1.65844 / 50.8 | element 4 |
| 7 | -31.025 | 0.2 | air |  |
| 8 | 20.414 | 4 | 1.51454 / 54.6 | element 5 |
| 9 | -10.751 | 1.1 | 1.79504 / 28.6 | element 6 |
| 10 | -16.341 | 1.94 | air |  |
| 11 | infinity | 1.2 | 1.6727 / 32.2 | element 7 |
| 12 | -92.799 | d12 | air |  |
| 13 | -22.417 | 3.3 | 1.79668 / 45.4 | element 8 |
| 14 | -13.251 | 2.5 | air |  |
| 15 | -11.169 | 1.5 | 1.84042 / 43.3 | element 9 |
| 16 | -25.812 | 0.03 | 1.49712 / 55.9 | element 10 |
| 17 | -28.8 | 2.5 | air | asphere |
| 18 | -16.898 | 1.3 | 1.64 / 60 | element 11 |
| 19 | -65.76 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -8.158E-06 | 1.488E-07 | -1.631E-09 | 5.443E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.8002 | mm | 0.123 | printed | lens table of Embodiment 10 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.0808 | mm | 0.0163 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 10 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.2483 | mm | 0.089 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 78.5001 | mm | 0.314 | printed | lens table of Embodiment 10 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.216 | mm | 0.197 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies between the front and the rear part of the first lens
  group.
