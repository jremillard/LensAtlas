# Camera lens, 4 elements, 7.1 mm, f/2.9

- lens: US7041958B2/example-3
- source: US7041958B2
- example: Numerical example 3 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.1
- f_number: 2.9
- half_field_deg: 26.65
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Lens system and image-taking apparatus
having the same". It has 4 elements and 2 aspheric surfaces. The focal length is 7.1 mm at f/2.9,
with a half field of 26.65 degrees.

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
- Half field: 26.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.598 | 0.5 | 1.48749 / 70.2 | element 1 |
| 2 | 2.722 | 3.25 | air |  |
| 3 | infinity | 0.64 | air | stop |
| 4 | 5.393 | 1.8 | 2.0033 / 28.3 | element 2 |
| 5 | -8.84 | 0.35 | air |  |
| 6 | -5.803 | 0.5 | 1.92286 / 18.9 | element 3 |
| 7 | 6.289 | 0.26 | air |  |
| 8 | -13.293 | 1.2 | 1.788 / 47.4 | element 4, asphere |
| 9 | -3.752 | 7.038236 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -197.489 | -1.01443E-02 | 2.12661E-03 | 0 | 0 |
| 9 | -8.16773 | -1.78215E-02 | 3.05029E-03 | -3.53805E-04 | 3.73836E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.1 | mm | 0.0284 | printed | Numerical example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space behind surface 5 is printed 8.35. It is taken as 0.35: the same space is 0.20 to 0.39 in
  the other examples, and only then does the focal length agree.
- The table was read by an AI from the text of the patent and traced before it was taken.
