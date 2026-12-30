# Camera lens, 3 elements, 3.55 mm, f/2.8

- lens: US7046460B2/example-5
- source: US7046460B2
- example: Example 5 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.55
- f_number: 2.8
- half_field_deg: 32.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Corporation from the patent "Image-formation optical system, and imaging
system". It has 3 elements and 3 aspheric surfaces. The focal length is 3.55 mm at f/2.8, with a
half field of 32.6 degrees.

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
- Half field: 32.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 1.781 | 0.7 | 1.7725 / 49.6 | element 1 |
| 3 | 2.507 | 0.66 | air |  |
| 4 | 2.129 | 0.6 | 1.50913 / 56.2 | element 2 |
| 5 | -43.514 | 0.51 | air | asphere |
| 6 | -17.179 | 0.6 | 1.57268 / 33.51 | element 3, asphere |
| 7 | 2.468 | 0.5 | air | asphere |
| 8 | infinity | 0.5 | 1.51633 / 64.14 | filter |
| 9 | infinity | 0.09672949 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 1000 | 7.54185E-02 | -2.75072E-02 | 0 |
| 6 | -1000 | -2.70404E-01 | 8.62262E-02 | -4.41128E-02 |
| 7 | 0 | -1.98374E-01 | 4.98813E-02 | -5.21494E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.55 | mm | 0.0142 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no image distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
