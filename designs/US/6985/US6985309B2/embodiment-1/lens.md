# Camera lens, 5 elements, 1 mm, f/2.81

- lens: US6985309B2/embodiment-1
- source: US6985309B2
- example: Embodiment 1, tables 1 and 2 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.81
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens". It has 5 elements and 4
aspheric surfaces. The focal length is 1 mm at f/2.81, with a half field of 39.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.32 | 0.3 | 1.51 / 56 | element 1, asphere |
| 2 | 0.46 | 0.24 | air | asphere |
| 3 | 1.41 | 0.9 | 1.62 / 36.3 | element 2 |
| 4 | -5.35 | 0.06 | air |  |
| 5 | infinity | 0.06 | air | stop |
| 6 | 1.32 | 1.21 | 1.75 / 52.3 | element 3 |
| 7 | -1.32 | 0.32 | 1.85 / 23.8 | element 4 |
| 8 | 7.61 | 0.04 | air |  |
| 9 | 2.45 | 0.33 | 1.51 / 56 | element 5, asphere |
| 10 | -1.28 | 0.95 | air | asphere |
| 11 | infinity | 0.2 | 1.52 / 64.1 | plate |
| 12 | infinity | 0.0271941 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.0000035 | -1.47E-01 | 2.71E-02 | 2.66E-01 | -2.63E-01 |
| 2 | -0.481 | -6.36E-01 | -4.3E+00 | 1.6E+01 | -3.34E+01 |
| 9 | 0 | 1.99E-01 | -1.75E-01 | 2.86E+00 | -8.24E+00 |
| 10 | -1.825 | 6.23E-01 | -4.31E-01 | 5.5E+00 | -1.11E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| P15 | (P1 + P5) / P, powers of surfaces 1 to 2 and 9 to 10 together divided by the power of the lens |  | -0.58 |  | 0.02 | printed | Embodiment 1, condition (P1+P5)/P |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The patent does not print the focal length. The table is scaled to about 1; its radii have two
  decimals only. The ratio (P1+P5)/P of the powers of lenses 1 and 5 to the whole lens is printed
  -0.58, the table gives -0.59.
- The table was read by an AI from the text of the patent and traced before it was taken.
