# Zoom lens, 10 elements, 30.801 to 78.509 mm, f/4.1 to 10.4

- lens: US5144489A/embodiment-11
- source: US5144489A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.801 to 78.509
- f_number: 4.1 to 10.4
- half_field_deg: 34.5 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact wide-angle zoom lens". It has 10 elements
and one aspheric surface. The focal length is 30.801 to 78.509 mm at f/4.1 to 10.4, with a half
field of 34.5 to 15.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.325 behind surface 10, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 30.8011 | 4.1 | 34.5 | 12.1095 | 4.200633 |
| 2 | 50.0032 | not given | not given | 5.3986 | 22.25231 |
| 3 | 78.5089 | 10.4 | 15.5 | 1.4901 | 49.040598 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.531 | 2.3 | 1.6968 / 55.6 | element 1 |
| 2 | 31.351 | 2.5 | air |  |
| 3 | -24.151 | 1.6 | 1.80411 / 46.5 | element 2 |
| 4 | 69.66 | 2 | air |  |
| 5 | 180.336 | 1.1 | 1.78797 / 47.5 | element 3 |
| 6 | 10.019 | 4.1 | 1.65844 / 50.8 | element 4 |
| 7 | -38.949 | 0.2 | air |  |
| 8 | 21.184 | 4 | 1.51454 / 54.6 | element 5 |
| 9 | -10.439 | 1.1 | 1.79504 / 28.6 | element 6 |
| 10 | -15.939 | 2.65 | air |  |
| 11 | infinity | 1.2 | 1.72825 / 28.3 | element 7 |
| 12 | -95.401 | d12 | air |  |
| 13 | -22.986 | 3.3 | 1.77279 / 49.4 | element 8 |
| 14 | -13.394 | 2.5 | air |  |
| 15 | -11.549 | 1.2 | 1.84042 / 43.3 | element 9 |
| 16 | -27.441 | 2.6 | air |  |
| 17 | -15.95 | 1.3 | 1.62041 / 60.1 | element 10 |
| 18 | -68.571 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | -5.153E-06 | 8.831E-08 | -5.498E-10 | 8.733E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.8011 | mm | 0.123 | printed | lens table of Embodiment 11 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.2036 | mm | 0.0168 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 50.0032 | mm | 0.2 | printed | lens table of Embodiment 11 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.2628 | mm | 0.0891 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 78.5089 | mm | 0.314 | printed | lens table of Embodiment 11 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.0717 | mm | 0.196 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies between the front and the rear part of the first lens
  group.
