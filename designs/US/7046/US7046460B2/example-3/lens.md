# Camera lens, 3 elements, 3.85 mm, f/2.96

- lens: US7046460B2/example-3
- source: US7046460B2
- example: Example 3 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.85
- f_number: 2.96
- half_field_deg: 30.85
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Corporation from the patent "Image-formation optical system, and imaging
system". It has 3 elements and 4 aspheric surfaces. The focal length is 3.85 mm at f/2.96, with a
half field of 30.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 1.295 | 0.81 | 1.50913 / 56.2 | element 1, asphere |
| 3 | 1.468 | 0.15 | air |  |
| 4 | 2.126 | 0.83 | 1.50913 / 56.2 | element 2 |
| 5 | -6.38 | 0.38 | air | asphere |
| 6 | -10.735 | 0.9 | 1.50913 / 56.2 | element 3, asphere |
| 7 | 1.967 | 0.5 | air | asphere |
| 8 | infinity | 0.5 | 1.51633 / 64.14 | filter |
| 9 | infinity | 0.2228536 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -3.71837E-02 | 7.63558E-03 | 0 |
| 5 | -5.446 | -1.27985E-01 | 5.14883E-02 | 0 |
| 6 | 0 | -4.209E-01 | 3.44052E-02 | -5.77484E-02 |
| 7 | -13.683 | -8.0869E-02 | 1.7129E-02 | -1.33388E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.85 | mm | 0.0154 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no image distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
