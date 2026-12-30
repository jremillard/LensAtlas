# Projector zoom lens, 12 elements, 17 to 14.4 mm, f/2.33 to 2.15

- lens: US6545817B2/example-1
- source: US6545817B2
- example: Example 1
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17 to 14.4
- f_number: 2.33 to 2.15
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A wide zoom lens for a liquid crystal projector, by Minolta, with one aspheric surface and room for
a prism between lens and panel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d11 | d16 | d22 | bf |
|---|---|---|---|---|---|---|---|
| 1 | 17 | 2.33 | 11.145 | 3.044 | 7.801 | 1.634 | 9.001092 |
| 2 | 15.8 | not given | 13.408 | 3.754 | 5.247 | 1.214 | 9.00104 |
| 3 | 14.4 | 2.15 | 16.524 | 4.213 | 2.587 | 0.3 | 9.000509 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.816 | 3 | 1.5168 / 64.2 | element 1 |
| 2 | 26.318 | 3.506 | air |  |
| 3 | 26.303 | 4 | 1.5251 / 56.38 | element 2 |
| 4 | 16 | 11.17 | air | asphere |
| 5 | 61.77 | 2 | 1.5168 / 64.2 | element 3 |
| 6 | 17.606 | d6 | air |  |
| 7 | 32.644 | 4.928 | 1.7545 / 32.83 | element 4 |
| 8 | -358.887 | 6.69 | air |  |
| 9 | -52.33 | 2.348 | 1.48749 / 70.44 | element 5 |
| 10 | -30.758 | 5.768 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -24.009 | 5.135 | 1.48749 / 70.44 | element 6 |
| 13 | -12.192 | 1.849 | 1.7545 / 32.83 | element 7 |
| 14 | -22.541 | 0.806 | air |  |
| 15 | -128.086 | 4.356 | 1.62041 / 60.34 | element 8 |
| 16 | -23.085 | d16 | air |  |
| 17 | -20.194 | 2 | 1.7552 / 27.53 | element 9 |
| 18 | 145.292 | 1.03 | air |  |
| 19 | -197.296 | 5.098 | 1.62041 / 60.34 | element 10 |
| 20 | -29.752 | 0.3 | air |  |
| 21 | 97.118 | 5.356 | 1.744 / 44.9 | element 11 |
| 22 | -73.886 | d22 | air |  |
| 23 | 49.476 | 5.036 | 1.62041 / 60.34 | element 12 |
| 24 | -192.215 | 2 | air |  |
| 25 | infinity | 21 | 1.5168 / 64.2 | prism |
| 26 | infinity | bf | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.86623 | 1.3318E-05 | -2.2378E-08 | 1.0542E-10 | -1.7194E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17 | mm | 0.068 | printed | heading of example 1 |
| f_2 | focal length | position 2 | 15.8 | mm | 0.0632 | printed | heading of example 1 |
| f_3 | focal length | position 3 | 14.4 | mm | 0.0576 | printed | heading of example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Epsilon of the patent is 1 + K. The table above has K.
- The light runs from the screen to the panel in this table, against the direction in the projector.
  The text asks for a half field of 35 degrees or more at the wide end, without a number for this
  example.
- The table was read by an AI from the text of the patent and traced before it was taken.
