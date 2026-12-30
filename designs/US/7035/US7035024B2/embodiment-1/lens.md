# Camera lens, 3 elements, 4.1 mm, f/4

- lens: US7035024B2/embodiment-1
- source: US7035024B2
- example: Embodiment 1, tables 1 to 3 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.1
- f_number: 4
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nidec Copal Corporation from the patent "Imaging lens". It has 3 elements and 4
aspheric surfaces. The focal length is 4.1 mm at f/4, with a half field of 29 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 700 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 1.893 | 1.12 | 1.48749 / 70.4 | element 1 |
| 3 | -4.187 | 0.41 | air |  |
| 4 | -0.981 | 1.17 | 1.50914 / 56.4 | element 2, asphere |
| 5 | -2.397 | 0.13 | air | asphere |
| 6 | 2.114 | 1.5 | 1.50914 / 56.4 | element 3, asphere |
| 7 | 3.019 | 0.45 | air | asphere |
| 8 | infinity | 0.3 | 1.51633 / 64.1 | plate |
| 9 | infinity | 0.2 | air |  |
| 10 | infinity | 0.3 | 1.51633 / 64.1 | plate |
| 11 | infinity | 0.3675757 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.862382 | 7.8392E-03 | -1.9869E-01 | 3.4182E-01 | -1.7043E-01 |
| 5 | -1.40173 | -2.3979E-03 | 6.9879E-03 | 8.3591E-04 | 2.8728E-03 |
| 6 | -2.749003 | -5.5564E-02 | 1.4401E-02 | -4.9223E-03 | 8.4089E-04 |
| 7 | -0.8341986 | -3.113E-02 | -2.3049E-03 | 5.7665E-04 | -3.4849E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.0164 | printed | Embodiment 1, tables 1 to 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The patent prints a back focus BF of 0.4; the image of an object at 700 mm lies at the last
  thickness.
- The table was read by an AI from the text of the patent and traced before it was taken.
