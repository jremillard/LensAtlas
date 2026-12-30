# Zoom lens, 3 elements, 36.19 to 67.7 mm, f/5.8 to 9.8

- lens: US5305148A/example-6
- source: US5305148A
- example: Example 6 in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.19 to 67.7
- f_number: 5.8 to 9.8
- half_field_deg: 30.9 to 17.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact varifocal lens". It has 3 elements
and 1 aspheric surface. The focal length is 36.19 to 67.7 mm at f/5.8 to 9.8, with a half field of
30.9 to 17.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 | d7 |
|---|---|---|---|---|---|---|
| 1 | 36.19 | 5.8 | 30.9 | 10.97 | 24.3 | 5.59637 |
| 2 | 49.78 | not given | not given | 11.63 | 17.33 | 19.99692 |
| 3 | 67.7 | 9.8 | 17.7 | 11.55 | 12.64 | 38.48148 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.94 | 1.5 | 1.58306 / 30.2 | element 1, asphere |
| 2 | 12.95 | d2 | air |  |
| 3 | 69.27 | 3 | 1.497 / 81.6 | element 2 |
| 4 | -14.66 | 2.74 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -16.93 | 1.7 | 1.71299 / 53.8 | element 3 |
| 7 | -81.53 | d7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.63E-05 | -4.46E-07 | -8.74E-10 | -1.77E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.19 | mm | 0.145 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 49.78 | mm | 0.199 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 67.7 | mm | 0.271 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text calls surface 7 "R8" and does not repeat the name of the space D6.
- The table was read by an AI from the text of the patent and traced before it was taken.
