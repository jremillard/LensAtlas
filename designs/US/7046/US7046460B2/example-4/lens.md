# Camera lens, 3 elements, 3.83 mm, f/2.74

- lens: US7046460B2/example-4
- source: US7046460B2
- example: Example 4 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.83
- f_number: 2.74
- half_field_deg: 30.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Corporation from the patent "Image-formation optical system, and imaging
system". It has 3 elements and 4 aspheric surfaces. The focal length is 3.83 mm at f/2.74, with a
half field of 30.9 degrees.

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
- Half field: 30.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 1.564 | 0.8 | 1.56384 / 60.67 | element 1 |
| 3 | 3.773 | 0.24 | air |  |
| 4 | 7.599 | 0.8 | 1.50913 / 56.2 | element 2, asphere |
| 5 | 14.647 | 0.52 | air | asphere |
| 6 | 2.891 | 0.96 | 1.50913 / 56.2 | element 3, asphere |
| 7 | 1.382 | 0.5 | air | asphere |
| 8 | infinity | 0.5 | 1.51633 / 64.14 | filter |
| 9 | infinity | 0.09893865 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -109.458 | -2.05429E-02 | 0 | 0 |
| 5 | -1000 | -7.44229E-02 | 7.88033E-02 | 0 |
| 6 | 1.208 | -3.88181E-01 | 1.90917E-01 | -7.73931E-02 |
| 7 | -7.065 | -8.13811E-02 | 2.21922E-02 | -3.71919E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.83 | mm | 0.0153 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no image distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
