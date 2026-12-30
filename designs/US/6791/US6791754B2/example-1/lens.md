# Camera lens, 15 elements, 392 mm, f/4.12

- lens: US6791754B2/example-1
- source: US6791754B2
- example: Example 1 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392
- f_number: 4.12
- half_field_deg: 3.16
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system having a diffractive optical
element, and optical apparatus". It has 15 elements with spherical surfaces only. The focal length
is 392 mm at f/4.12, with a half field of 3.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the design wavelength
  of 587.6 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.16 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.683 | 9.4 | 1.56384 / 60.7 | element 1 |
| 2 | 319.64 | 9 | 1.51633 / 64.1 | element 2, diffractive |
| 3 | -478.031 | 16.76 | air |  |
| 4 | 96.413 | 8.6 | 1.51823 / 58.9 | element 3 |
| 5 | 472.518 | 3.11 | air |  |
| 6 | -495.228 | 3.6 | 1.7495 / 35.3 | element 4 |
| 7 | 135.791 | 4.08 | air |  |
| 8 | 71.132 | 8.4 | 1.48749 / 70.2 | element 5 |
| 9 | 245.218 | 0.8 | air |  |
| 10 | 51.628 | 5.3 | 1.6727 / 32.1 | element 6 |
| 11 | 40.134 | 39.15 | air |  |
| 12 | 1141.04 | 1.8 | 1.43387 / 95.1 | element 7 |
| 13 | 56.18 | 22.84 | air |  |
| 14 | infinity | 10.5 | air | stop |
| 15 | 90.269 | 1.3 | 1.80518 / 25.4 | element 8 |
| 16 | 34.628 | 4.7 | 1.48749 / 70.2 | element 9 |
| 17 | -87.04 | 0.5 | air |  |
| 18 | 68.906 | 3.85 | 1.76182 / 26.5 | element 10 |
| 19 | -59.203 | 1.3 | 1.804 / 46.6 | element 11 |
| 20 | 32.357 | 3.41 | air |  |
| 21 | -74.136 | 1.3 | 1.804 / 46.6 | element 12 |
| 22 | 131.844 | 1.53 | air |  |
| 23 | 75.659 | 6.2 | 1.6398 / 34.5 | element 13 |
| 24 | -31.349 | 1.4 | 1.804 / 46.6 | element 14 |
| 25 | -170.115 | 14.65 | air |  |
| 26 | 82.731 | 6.6 | 1.51633 / 64.1 | element 15 |
| 27 | -106.118 | 0.72 | air |  |
| 28 | infinity | 2.2 | 1.51633 / 64.1 | plate |
| 29 | infinity | 63.3369 | air | to the image |

Materials are index / Abbe number.

Diffractive terms, in mm of light path at 0.5876 µm:

| surface | C2 | C4 |
|---|---|---|
| 2 | -4.22716E-05 | 4.71244E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392 | mm | 1.57 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive phase is printed as φ = (2π/λ)(C1 Y² + C2 Y⁴ + ...), so its coefficients are path
  lengths in mm.
- The surface has a grating of real, thin layers in the patent; only its phase is listed.
- The twin patent US6473232B2 prints the radius of surface 22 as 131.344 instead of 131.844; this
  one fits.
- The table was read by an AI from the text of the patent and traced before it was taken.
