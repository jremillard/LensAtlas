# Camera lens, 3 elements, 100 mm, f/3.5

- lens: US4542961A/example-6
- source: US4542961A
- example: Example 6 in text.md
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
and 1 aspheric surface. The focal length is 100 mm at f/3.5, with a half field of 32.5 degrees.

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
| 1 | 29.68 | 9.16 | 1.841 / 43.2 | element 1 |
| 2 | 90.53 | 2.49 | air |  |
| 3 | -251.74 | 2.35 | 1.72825 / 28.5 | element 2 |
| 4 | 28.04 | 6.42 | air |  |
| 5 | 130.34 | 4.72 | 1.72 / 43.7 | element 3 |
| 6 | -72.06 | 79.33563 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A6 | A8 | A10 |
|---|---|---|---|---|
| 6 | 0 | -4.54E-10 | -3.41E-12 | -2.43E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 6 in text.md |
| f12 | focal length of surfaces 1 to 4 |  | -428 | mm | 1.5 | printed | Example 6 in text.md, printed as a multiple of f |
| f3 | focal length of surfaces 5 and 6 |  | 65.1 | mm | 0.2 | printed | Example 6 in text.md, printed as a multiple of f |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space D6 behind the last lens goes to the diaphragm.
- Examples 2 and 6 have the same radii and spaces; only the aspheric surface differs.
- The table was read by an AI from the text of the patent and traced before it was taken.
