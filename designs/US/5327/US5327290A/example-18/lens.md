# Zoom lens, 5 elements, 39.3 to 86.6 mm, f/3.6 to 7.9

- lens: US5327290A/example-18
- source: US5327290A
- example: Example 18 in text.md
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
| 1 | 39.3 | 3.6 | 9.857 | 9.217289 |
| 2 | 58.5 | 5.3 | 5.168 | 24.8046 |
| 3 | 86.6 | 7.9 | 2.04 | 47.69943 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.226 | 1.8 | 1.5168 / 64.2 | element 1, asphere |
| 2 | 260.756 | 0.95 | air |  |
| 3 | -17.957 | 1 | 1.77551 / 37.9 | element 2 |
| 4 | -63.336 | 4.675 | air |  |
| 5 | 35.604 | 3.5 | 1.5168 / 64.2 | element 3 |
| 6 | -16.184 | 2 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | -34.374 | 4 | 1.7552 / 27.51 | element 4, asphere |
| 9 | -30.29 | 6 | air |  |
| 10 | -10.772 | 1.044 | 1.7495 / 50 | element 5, asphere |
| 11 | -39.13 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 1.5 | 0 | 0 | 0 | 0 | 0 |
| 6 | -1 | 3.7578E-05 | 7.2107E-08 | -6.4255E-10 | -1.2552E-11 | 2.2453E-13 |
| 8 | 0 | 4.3632E-05 | 2.4093E-07 | -4.1143E-10 | -4.0459E-11 | 4.3122E-13 |
| 10 | 0 | 5.3459E-06 | 1.0294E-07 | -4.6518E-09 | 7.7993E-11 | 1.3476E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | Example 18 in text.md |
| f_2 | focal length | position 2 | 58.5 | mm | 0.234 | printed | Example 18 in text.md |
| f_3 | focal length | position 3 | 86.6 | mm | 0.346 | printed | Example 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
