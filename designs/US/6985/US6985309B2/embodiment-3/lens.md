# Camera lens, 5 elements, 1 mm, f/2.81

- lens: US6985309B2/embodiment-3
- source: US6985309B2
- example: Embodiment 3, tables 5 and 6 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.81
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens". It has 5 elements and 3
aspheric surfaces. The focal length is 1 mm at f/2.81, with a half field of 39.2 degrees.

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
- Half field: 39.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.5 | 0.3 | 1.53 / 55.5 | element 1, asphere |
| 2 | 0.46 | 0.45 | air | asphere |
| 3 | 1.18 | 0.33 | 1.82 / 36.1 | element 2 |
| 4 | 15.17 | 0.28 | air |  |
| 5 | infinity | 0.04 | air | stop |
| 6 | 1.57 | 0.43 | 1.82 / 46.2 | element 3 |
| 7 | -0.66 | 0.3 | 1.75 / 27.3 | element 4 |
| 8 | 2.38 | 0.04 | air |  |
| 9 | 2.67 | 0.3 | 1.53 / 55.5 | element 5 |
| 10 | -1.64 | 0.95 | air | asphere |
| 11 | infinity | 0.2 | 1.52 / 64.1 | plate |
| 12 | infinity | -0.01929322 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.9999997 | -1.63E-02 | -1.43E-02 | 6.01E-02 | -3.57E-02 |
| 2 | -0.427 | -1.67E-01 | -1.52E+00 | 4.16E+00 | -1.57E+01 |
| 10 | -1.825 | 5.46E-01 | 1.65E+00 | -4.55E+00 | 8.69E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| P15 | (P1 + P5) / P, powers of surfaces 1 to 2 and 9 to 10 together divided by the power of the lens |  | -0.56 |  | 0.02 | printed | Embodiment 3, condition (P1+P5)/P |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The patent does not print the focal length. The table is scaled to about 1; its radii have two
  decimals only. The ratio (P1+P5)/P of the powers of lenses 1 and 5 to the whole lens is printed
  -0.56, the table gives -0.55.
- The table was read by an AI from the text of the patent and traced before it was taken.
