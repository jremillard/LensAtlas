# Zoom lens, 7 elements, 35 to 90 mm, f/3.74 to 7.45

- lens: US5148321A/embodiment-4
- source: US5148321A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 90
- f_number: 3.74 to 7.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 7
elements and 2 aspheric surfaces. The focal length is 35 to 90 mm at f/3.74 to 7.45. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d3 | d12 | d14 |
|---|---|---|---|---|---|
| 1 | 35 | 3.74 | 2.9 | 16.283 | 7.444957 |
| 2 | 55.7 | not given | 9.959 | 9.235 | 23.00541 |
| 3 | 90 | 7.45 | 15.281 | 3.916 | 48.04089 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.0136 | 0.999 | 1.6398 / 34.48 | element 1 |
| 2 | 10.6689 | 2.9151 | 1.48749 / 70.2 | element 2 |
| 3 | 24.7274 | d3 | air |  |
| 4 | infinity | 0.9995 | air | stop |
| 5 | -12.6296 | 1.0193 | 1.79952 / 42.24 | element 3 |
| 6 | -27.9727 | 0.7826 | air |  |
| 7 | 12.1977 | 1.4125 | 1.7495 / 35.27 | element 4 |
| 8 | 11.6861 | 0.8005 | air |  |
| 9 | 37.2819 | 2.5457 | 1.56384 / 60.69 | element 5 |
| 10 | -18.7435 | 0.3053 | air | asphere |
| 11 | -24.7473 | 1.5087 | 1.65844 / 50.86 | element 6 |
| 12 | -15.3555 | d12 | air |  |
| 13 | -15.7248 | 1.7985 | 1.51633 / 64.15 | element 7, asphere |
| 14 | 84.6331 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 8.3865E-05 | -1.2016E-08 | 3.0902E-08 | -9.5688E-10 |
| 13 | 0 | 5.2462E-05 | 2.947E-07 | -1.6378E-09 | 5.539E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 55.7 | mm | 0.223 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 90 | mm | 0.36 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Added after a second look at the text: the aspheric terms that the first reading had lost (surface
  13: A10).
- A, B, C and D are the aspheric terms of 4th, 6th, 8th and 10th order.
- The Abbe number of the first lens is printed as 234.48; glass with the index 1.63980 has 34.48.
- The table was read by an AI from the text of the patent and traced before it was taken.
