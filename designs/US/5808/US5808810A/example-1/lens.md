# Zoom lens, 7 elements, 5.15 to 14.935 mm, f/2.87 to 4.87

- lens: US5808810A/example-1
- source: US5808810A
- example: Example 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 14.935
- f_number: 2.87 to 4.87
- half_field_deg: 31.45 to 11.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact rear focusing zoom lens system".
It has 7 elements and 3 aspheric surfaces. The focal length is 5.15 to 14.935 mm at f/2.87 to 4.87,
with a half field of 31.45 to 11.9 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d7 | d15 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 2.87 | 31.45 | 1.5 | 8.764 | 7.247 | 1.2 | 2.399869 |
| 2 | 8.77 | 3.34 | 19.75 | 7.067 | 3.197 | 5.149 | 3.297 | 2.400257 |
| 3 | 14.935 | 4.87 | 11.9 | 9.064 | 1.2 | 1.2 | 7.247 | 2.399293 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.4252 | 2.4 | 1.48749 / 70.21 | element 1 |
| 2 | -213.7959 | d2 | air |  |
| 3 | -391.6978 | 0.8 | 1.60311 / 60.7 | element 2 |
| 4 | 4.2124 | 1.85 | air |  |
| 5 | 19.9326 | 2.3 | 1.80518 / 25.43 | element 3 |
| 6 | 70.4156 | d6 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | 15.2055 | 2.4 | 1.6779 / 55.33 | element 4, asphere |
| 9 | -27.0786 | 0.15 | air |  |
| 10 | 7.7585 | 2.7 | 1.56873 / 63.16 | element 5 |
| 11 | 158.3594 | 0.15 | air |  |
| 12 | 23.4164 | 0.8 | 1.84666 / 23.78 | element 6 |
| 13 | 5.6921 | 1.2 | air |  |
| 14 | 41.1812 | 2.4 | 1.70154 / 41.24 | element 7, asphere |
| 15 | -12.281 | d15 | air |  |
| 16 | infinity | 3.2222 | 1.51633 / 64.15 | plane plate |
| 17 | infinity | 1.7778 | 1.617 / 62.79 | plane plate |
| 18 | infinity | 1.1111 | air |  |
| 19 | infinity | 0.8333 | 1.51633 / 64.15 | plane plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -6.4387E-04 | -1.9207E-05 | -1.2155E-06 | 1.4868E-07 | -1.0117E-08 |
| 8 | 0 | -2.0333E-04 | -9.2602E-06 | 3.9722E-07 | 3.7701E-08 | -2.8378E-09 |
| 14 | 0 | 8.9157E-05 | -1.3822E-05 | 3.4891E-06 | -2.3673E-07 | 7.6891E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 8.77 | mm | 0.0351 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 14.935 | mm | 0.0597 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected: the terms A6 and A8 of surface 8 are printed +0.92602 x 10^-5 and -0.39722 x
  10^-5 and taken as -0.92602 x 10^-5 and +0.39722 x 10^-6. With them the light meets within 0.004
  mm on the axis and at a third of the field at all positions, as in the other examples; as printed
  it is spread over 0.04 to 0.25 mm. Of all pairs of changed signs and powers of ten no other comes
  near.
- For a near object the second lens group moves by 0.449, 0.579 and 0.640.
- The table was read by an AI from the text of the patent and traced before it was taken.
