# Camera lens, 3 elements, 100 mm, f/3.5

- lens: US4542961A/example-8
- source: US4542961A
- example: Example 8 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Triplet type objective". It has 3 elements
and 2 aspheric surfaces. The focal length is 100 mm at f/3.5, with a half field of 32.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 3.53 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.24 | 11.65 | 1.7725 / 49.6 | element 1 |
| 2 | 94.62 | 4.92 | air |  |
| 3 | -118.35 | 2.34 | 1.7552 / 27.5 | element 2 |
| 4 | 35.21 | 5.22 | air |  |
| 5 | 132.04 | 4.24 | 1.883 / 40.8 | element 3, asphere |
| 6 | -72.01 | 77.50004 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A6 | A8 | A10 |
|---|---|---|---|---|
| 5 | 0 | 1.09E-09 | 7.88E-12 | 6.07E-14 |
| 6 | 0 | 1.36E-09 | 9.45E-12 | 3.64E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 8 in text.md |
| f12 | focal length of surfaces 1 to 4 |  | -213 | mm | 1.5 | printed | Example 8 in text.md, printed as a multiple of f |
| f3 | focal length of surfaces 5 and 6 |  | 53.3 | mm | 0.2 | printed | Example 8 in text.md, printed as a multiple of f |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space D6 behind the last lens goes to the diaphragm.
- Examples 4 and 8 have the same radii and spaces; only the aspheric surfaces differ.
- The table was read by an AI from the text of the patent and traced before it was taken.
