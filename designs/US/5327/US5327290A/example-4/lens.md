# Zoom lens, 4 elements, 39.3 to 86.6 mm, f/3.6 to 7.9

- lens: US5327290A/example-4
- source: US5327290A
- example: Example 4 in text.md
- type: zoom lens
- elements: 4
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
has 4 elements and 4 aspheric surfaces. The focal length is 39.3 to 86.6 mm at f/3.6 to 7.9. The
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

| position | focal length | F-number | d7 | d9 |
|---|---|---|---|---|
| 1 | 39.3 | 3.6 | 21.5 | 8.729491 |
| 2 | 58.5 | 5.3 | 15.201 | 25.8251 |
| 3 | 86.6 | 7.9 | 11 | 50.92446 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.272 | 1.8 | 1.5168 / 64.2 | element 1, asphere |
| 2 | 151.188 | 3.343 | air |  |
| 3 | -16.213 | 1 | 1.77551 / 37.9 | element 2 |
| 4 | -99.027 | 6.125 | air | asphere |
| 5 | 47.993 | 3.5 | 1.5168 / 64.2 | element 3 |
| 6 | -13.288 | 2 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | -29.261 | 1.044 | 1.7495 / 50 | element 4, asphere |
| 9 | 59.197 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 1.0803 | 1.7237E-05 | 6.3541E-08 | -4.7391E-10 | -2.0451E-12 | -6.07E-15 |
| 4 | -0.01304 | 2.8086E-05 | -7.3078E-08 | -6.7526E-10 | -8.2633E-12 | -1.9752E-13 |
| 6 | -1.2209 | 7.1791E-06 | -1.0362E-08 | 4.0625E-10 | 3.241E-12 | -5.3636E-14 |
| 8 | -0.29006 | 3.0809E-05 | -1.4938E-07 | 1.9104E-10 | 6.6289E-12 | -3.1809E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 58.5 | mm | 0.234 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 86.6 | mm | 0.346 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
