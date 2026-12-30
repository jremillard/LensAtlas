# Zoom lens, 5 elements, 39.3 to 86.6 mm, f/3.6 to 7.9

- lens: US5327290A/example-17
- source: US5327290A
- example: Example 17 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 86.6
- f_number: 3.6 to 7.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 5 elements and 4 aspheric surfaces. The focal length is 39.3 to 86.6 mm at f/3.6 to 7.9. The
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
| 1 | 39.3 | 3.6 | 10.202 | 9.954918 |
| 2 | 58.5 | 5.3 | 5.306 | 26.22546 |
| 3 | 86.6 | 7.9 | 2.04 | 50.122 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.078 | 1.8 | 1.5168 / 64.2 | element 1, asphere |
| 2 | 276.227 | 0.87 | air |  |
| 3 | -18.044 | 1 | 1.77551 / 37.9 | element 2 |
| 4 | -102.95 | 4.675 | air |  |
| 5 | 27.314 | 3.5 | 1.5168 / 64.2 | element 3 |
| 6 | -16.223 | 2 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | -35.276 | 4 | 1.7552 / 27.51 | element 4, asphere |
| 9 | -28.708 | 6 | air |  |
| 10 | -10.831 | 1.044 | 1.7495 / 50 | element 5, asphere |
| 11 | -41.196 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 1.5 | 0 | 0 | 0 | 0 | 0 |
| 6 | -1 | 4.1708E-05 | 7.2248E-08 | -8.0125E-10 | -1.2351E-11 | 2.3096E-13 |
| 8 | 0 | 4.1282E-05 | 1.7308E-07 | -2.9099E-10 | -4.209E-11 | 3.922E-13 |
| 10 | 0 | 3.1957E-06 | 1.0038E-07 | -4.5587E-09 | 7.8343E-11 | 1.2848E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | Example 17 in text.md |
| f_2 | focal length | position 2 | 58.5 | mm | 0.234 | printed | Example 17 in text.md |
| f_3 | focal length | position 3 | 86.6 | mm | 0.346 | printed | Example 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
