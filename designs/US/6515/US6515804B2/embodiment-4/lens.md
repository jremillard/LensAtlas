# Zoom lens, 7 elements, 4.5 to 12.9 mm, f/2.51 to 4.5

- lens: US6515804B2/embodiment-4
- source: US6515804B2
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 12.9
- f_number: 2.51 to 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 7 elements
and 3 aspheric surfaces. The focal length is 4.5 to 12.9 mm at f/2.51 to 4.5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d12 | d14 | d19 |
|---|---|---|---|---|---|---|
| 1 | 4.5 | 2.51 | 12.84927 | 3 | 0.5 | 1.66844 |
| 2 | 8.7076 | not given | 4.77463 | 8.12568 | 0.5 | 1.728795 |
| 3 | 12.9 | 4.5 | 2 | 13.33737 | 0.5 | 1.734023 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.4649 | 1 | 1.801 / 34.97 | element 1 |
| 2 | 5.7101 | 2.4859 | air |  |
| 3 | 300 | 0.9 | 1.6935 / 53.21 | element 2 |
| 4 | 10.0496 | 0.2 | air | asphere |
| 5 | 8.3439 | 1.8232 | 1.80518 / 25.42 | element 3 |
| 6 | 33.8392 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 14.7277 | 2.8383 | 1.58913 / 61.14 | element 4, asphere |
| 9 | -10.934 | 0.3 | air |  |
| 10 | 4.2185 | 2.3364 | 1.6968 / 55.53 | element 5 |
| 11 | 9.1355 | 0.5 | 1.84666 / 23.78 | element 6 |
| 12 | 2.9663 | d12 | air |  |
| 13 | -24270 | 1.7314 | 1.58913 / 61.14 | element 7, asphere |
| 14 | -7.225 | d14 | air |  |
| 15 | infinity | 0.8 | 1.51633 / 64.14 | filter |
| 16 | infinity | 1 | 1.54771 / 62.84 | filter |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 | filter |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -2.6055E-04 | 2.4879E-05 | -1.7356E-06 | 3.7237E-08 |
| 8 | 0 | -4.8239E-04 | -1.3488E-07 | 3.7095E-07 | -3.4605E-08 |
| 13 | 0 | -7.47E-04 | 1.3414E-06 | -9.1025E-09 | -1.7156E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.018 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 12.9 | mm | 0.0516 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
