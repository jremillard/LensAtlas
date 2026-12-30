# Zoom lens, 5 elements, 39.3 to 86.6 mm, f/3.6 to 8

- lens: US5327290A/example-26
- source: US5327290A
- example: Example 26 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 86.6
- f_number: 3.6 to 8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 5 elements and 5 aspheric surfaces. The focal length is 39.3 to 86.6 mm at f/3.6 to 8. The table
gives 3 positions.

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
| 1 | 39.3 | 3.6 | 9.408 | 7.692822 |
| 2 | 58.5 | 5.4 | 4.988 | 22.38344 |
| 3 | 86.6 | 8 | 2.04 | 43.95741 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.425 | 1.8 | 1.5168 / 64.2 | element 1, asphere |
| 2 | 570.913 | 0.95 | air |  |
| 3 | -19.271 | 1 | 1.77551 / 37.9 | element 2 |
| 4 | -40.386 | 4.675 | air | asphere |
| 5 | -515.44 | 3.5 | 1.5168 / 64.2 | element 3 |
| 6 | -14.301 | 2 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | -28.404 | 4 | 1.75 / 25.14 | element 4, asphere |
| 9 | -31.797 | 6 | air |  |
| 10 | -10.808 | 1.044 | 1.7545 / 51.57 | element 5, asphere |
| 11 | -31.774 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 1.5 | -1.8344E-05 | -2.1208E-08 | 0 | 0 | 0 |
| 4 | 0 | 2.8614E-07 | 5.2158E-08 | 3.5127E-11 | 0 | 0 |
| 6 | -1 | 3.2427E-05 | 6.0231E-08 | -5.6481E-10 | -1.481E-11 | 1.9944E-13 |
| 8 | 0 | 5.3837E-05 | 3.2092E-07 | -1.0082E-09 | -3.5108E-11 | 5.1709E-13 |
| 10 | 0 | 9.6372E-06 | 1.3117E-07 | -4.8279E-09 | 7.7903E-11 | 1.7155E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | Example 26 in text.md |
| f_2 | focal length | position 2 | 58.5 | mm | 0.234 | printed | Example 26 in text.md |
| f_3 | focal length | position 3 | 86.6 | mm | 0.346 | printed | Example 26 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
