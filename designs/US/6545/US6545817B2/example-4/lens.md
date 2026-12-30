# Projector zoom lens, 11 elements, 17 to 14.4 mm, f/2.33 to 2.15

- lens: US6545817B2/example-4
- source: US6545817B2
- example: Example 4
- type: zoom projection lens
- elements: 12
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

| position | focal length | F-number | d6 | d11 | d14 | d20 | bf |
|---|---|---|---|---|---|---|---|
| 1 | 17 | 2.33 | 7.303 | 2.1 | 3.979 | 4.859 | 9.001039 |
| 2 | 15.8 | not given | 10.223 | 1.9 | 2.789 | 3.328 | 9.001432 |
| 3 | 14.4 | 2.15 | 14.35 | 1.528 | 2.063 | 0.3 | 9.001022 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.664 | 3 | 1.5168 / 64.2 | element 1 |
| 2 | 30.851 | 0.3 | air |  |
| 3 | 26.63 | 4 | 1.5251 / 56.38 | element 2 |
| 4 | 17 | 14.284 | air | asphere |
| 5 | 76.538 | 2 | 1.5168 / 64.2 | element 3 |
| 6 | 22.445 | d6 | air |  |
| 7 | 35.146 | 6.267 | 1.7552 / 27.53 | element 4 |
| 8 | -369.248 | 0.3 | air |  |
| 9 | 17.179 | 5.241 | 1.62041 / 60.34 | element 5 |
| 10 | 10.643 | 10.108 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 55.621 | 3.267 | 1.7552 / 27.53 | element 6 |
| 13 | 31.128 | 8 | 1.5168 / 64.2 | element 7 |
| 14 | -15.521 | d14 | air |  |
| 15 | -18.828 | 2 | 1.7552 / 27.53 | element 8 |
| 16 | 58.974 | 1.911 | air |  |
| 17 | -112.156 | 4.795 | 1.62041 / 60.34 | element 9 |
| 18 | -27.276 | 0.3 | air |  |
| 19 | 72.945 | 7.678 | 1.62041 / 60.34 | element 10 |
| 20 | -43.85 | d20 | air |  |
| 21 | 63.631 | 6.307 | 1.717 / 47.98 | element 11 |
| 22 | -122.093 | 2 | air |  |
| 23 | infinity | 21 | 1.5168 / 64.2 | prism |
| 24 | infinity | bf | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.4483 | 2.1508E-06 | -8.1513E-09 | 2.0719E-11 | -2.3444E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17 | mm | 0.068 | printed | heading of example 4 |
| f_2 | focal length | position 2 | 15.8 | mm | 0.0632 | printed | heading of example 4 |
| f_3 | focal length | position 3 | 14.4 | mm | 0.0576 | printed | heading of example 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Epsilon of the patent is 1 + K. The table above has K.
- The light runs from the screen to the panel in this table, against the direction in the projector.
  The text asks for a half field of 35 degrees or more at the wide end, without a number for this
  example.
- The table was read by an AI from the text of the patent and traced before it was taken.
