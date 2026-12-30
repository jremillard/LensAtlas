# Camera lens, 3 elements, 3.8 mm, f/2.85

- lens: US7035024B2/embodiment-4
- source: US7035024B2
- example: Embodiment 4, tables 10 to 12 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.8
- f_number: 2.85
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nidec Copal Corporation from the patent "Imaging lens". It has 3 elements and 4
aspheric surfaces. The focal length is 3.8 mm at f/2.85, with a half field of 31 degrees.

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
- Half field: 31 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 2 | 1 | 1.50914 / 56.4 | element 1 |
| 3 | -7.09 | 0.44 | air |  |
| 4 | -0.992 | 0.97 | 1.50914 / 56.4 | element 2, asphere |
| 5 | -1.704 | 0.1 | air | asphere |
| 6 | 1.982 | 1.04 | 1.50914 / 56.4 | element 3, asphere |
| 7 | 2.536 | 0.56 | air | asphere |
| 8 | infinity | 0.45 | 1.51633 / 64.1 | plate |
| 9 | infinity | 0.2 | air |  |
| 10 | infinity | 0.3 | 1.51633 / 64.1 | plate |
| 11 | infinity | 0.5157792 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.914977 | 6.7813E-02 | -1.0197E-01 | 9.1784E-02 | -2.8052E-02 |
| 5 | -3.289778 | -1.0446E-02 | 1.2025E-02 | -3.2957E-03 | 3.1987E-03 |
| 6 | -1 | -6.6725E-02 | -1.3403E-04 | -8.1653E-04 | -1.0059E-03 |
| 7 | -1.943849 | -4.0313E-02 | -2.5911E-04 | -1.1559E-03 | 1.5674E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.0152 | printed | Embodiment 4, tables 10 to 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The printed focal length is rounded; the table gives 3.817 mm.
- The patent prints a back focus BF of 0.5; the image of an object at 700 mm lies at the last
  thickness.
- The table was read by an AI from the text of the patent and traced before it was taken.
