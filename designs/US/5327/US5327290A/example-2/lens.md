# Zoom lens, 5 elements, 39.3 to 86.6 mm, f/3.6 to 7.9

- lens: US5327290A/example-2
- source: US5327290A
- example: Example 2 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 86.6
- f_number: 3.6 to 7.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 5 elements and 5 aspheric surfaces. The focal length is 39.3 to 86.6 mm at f/3.6 to 7.9. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent marks the conic by ε = 1 + K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d7 | d11 |
|---|---|---|---|---|
| 1 | 39.3 | 3.6 | 10.172 | 10.5561 |
| 2 | 58.5 | 5.3 | 5.294 | 26.76693 |
| 3 | 86.6 | 7.9 | 2.04 | 50.57456 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.97 | 1.8 | 1.5168 / 64.2 | element 1, asphere |
| 2 | 586.748 | 0.87 | air |  |
| 3 | -21.818 | 1 | 1.77551 / 37.9 | element 2 |
| 4 | 390.318 | 4.675 | air | asphere |
| 5 | 30.678 | 3.5 | 1.5168 / 64.2 | element 3 |
| 6 | -15.945 | 2 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | -47.084 | 4 | 1.7552 / 27.51 | element 4, asphere |
| 9 | -27.13 | 4 | air |  |
| 10 | -10.117 | 1.044 | 1.7495 / 50 | element 5, asphere |
| 11 | -50.063 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|
| 1 | 0.6431 | 1.1309E-03 | 9.77E-06 | 1.4592E-07 | 1.4708E-10 | 1.6851E-11 | 1.2321E-13 |
| 4 | -9e-05 | 1.8228E-03 | 1.5635E-05 | 1.717E-07 | -1.5512E-09 | -5.6544E-12 | -5.5094E-16 |
| 6 | -0.82112 | 3.9011E-05 | 3.5354E-05 | 1.8277E-07 | -1.1572E-08 | 4.1379E-10 | -4.7714E-12 |
| 8 | 0 | 0 | 5.7941E-05 | 2.8082E-07 | 2.4493E-09 | -7.4654E-11 | 9.174E-13 |
| 10 | 0 | 0 | 1.4506E-06 | 2.085E-07 | -1.3795E-08 | 2.8038E-10 | -1.2568E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 58.5 | mm | 0.234 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 86.6 | mm | 0.346 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
