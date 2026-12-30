# Camera lens, 3 elements, 4.3 mm, f/4

- lens: US7035024B2/embodiment-2
- source: US7035024B2
- example: Embodiment 2, tables 4 to 6 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.3
- f_number: 4
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nidec Copal Corporation from the patent "Imaging lens". It has 3 elements and 4
aspheric surfaces. The focal length is 4.3 mm at f/4, with a half field of 29 degrees.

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
| 2 | 2.152 | 1.15 | 1.48749 / 70.4 | element 1 |
| 3 | -3.497 | 0.43 | air |  |
| 4 | -0.954 | 1.15 | 1.50914 / 56.4 | element 2, asphere |
| 5 | -2.281 | 0.1 | air | asphere |
| 6 | 2.094 | 1.53 | 1.50914 / 56.4 | element 3, asphere |
| 7 | 2.881 | 0.45 | air | asphere |
| 8 | infinity | 0.45 | 1.51633 / 64.1 | plate |
| 9 | infinity | 0.2 | air |  |
| 10 | infinity | 0.3 | 1.51633 / 64.1 | plate |
| 11 | infinity | 0.4935024 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -2.012741 | 1.577E-03 | -1.5701E-02 | 1.4184E-02 | -1.114E-03 |
| 5 | -2.756035 | -1.718E-03 | 3.3794E-02 | -1.8891E-02 | 4.543E-03 |
| 6 | -2.157114 | -5.0479E-02 | 1.7071E-02 | -6.063E-03 | 6.37E-04 |
| 7 | -0.538772 | -2.8183E-02 | 1.208E-03 | -5.48E-04 | 6.005E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.0172 | printed | Embodiment 2, tables 4 to 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The patent prints a back focus BF of 0.4; the image of an object at 700 mm lies at the last
  thickness.
- The table was read by an AI from the text of the patent and traced before it was taken.
