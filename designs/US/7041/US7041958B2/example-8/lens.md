# Camera lens, 4 elements, 7 mm, f/2.9

- lens: US7041958B2/example-8
- source: US7041958B2
- example: Numerical example 8 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7
- f_number: 2.9
- half_field_deg: 26.85
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Lens system and image-taking apparatus
having the same". It has 4 elements and 2 aspheric surfaces. The focal length is 7 mm at f/2.9, with
a half field of 26.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.71 | 0.5 | 1.48749 / 70.2 | element 1 |
| 2 | 4 | 1.21 | air |  |
| 3 | infinity | -0.04 | air | stop |
| 4 | 4.533 | 1.26 | 2.0033 / 28.3 | element 2 |
| 5 | -9.985 | 0.34 | air |  |
| 6 | -3.93 | 0.5 | 1.92286 / 18.9 | element 3 |
| 7 | 12.213 | 0.5 | air |  |
| 8 | -10.286 | 0.92 | 1.7725 / 49.6 | element 4, asphere |
| 9 | -3.04 | 7.052094 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -143.606 | -1.56457E-02 | 4.8094E-03 | 0 | 0 |
| 9 | -6.49558 | -2.65802E-02 | 5.62788E-03 | -9.32248E-04 | 1.92313E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7 | mm | 0.028 | printed | Numerical example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant of surface 9 is printed -8.49558. It is taken as -6.49558: the other examples
  have -5.8 to -8.4, and with the printed number the light does not come together.
- The table was read by an AI from the text of the patent and traced before it was taken.
