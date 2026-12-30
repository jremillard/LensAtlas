# Camera lens, 10 elements, 24.61 mm, f/1.45

- lens: US6791754B2/example-3
- source: US6791754B2
- example: Example 3 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.61
- f_number: 1.45
- half_field_deg: 41.32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system having a diffractive optical
element, and optical apparatus". It has 10 elements and 1 aspheric surface. The focal length is
24.61 mm at f/1.45, with a half field of 41.32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ + C12
  r¹² + C14 r¹⁴ + C16 r¹⁶ + C18 r¹⁸ + C20 r²⁰ in mm at the design wavelength of 587.6 nm, first
  order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.32 | 2.8 | 1.6968 / 55.5 | element 1 |
| 2 | 31.224 | 5.77 | air |  |
| 3 | 58.654 | 2.3 | 1.6968 / 55.5 | element 2 |
| 4 | 32.021 | 6.94 | air |  |
| 5 | 220.248 | 4.36 | 1.713 / 53.8 | element 3 |
| 6 | -101.757 | 4.09 | air |  |
| 7 | 72.682 | 2.96 | 1.84666 / 23.8 | element 4 |
| 8 | 340.356 | 1.7 | 1.497 / 81.6 | element 5 |
| 9 | 23.248 | 12.21 | air |  |
| 10 | 30.622 | 6.82 | 1.804 / 46.6 | element 6 |
| 11 | -58.996 | 0.15 | air |  |
| 12 | -1174.273 | 1.48 | 1.72825 / 28.5 | element 7 |
| 13 | 38.385 | 4.63 | air |  |
| 14 | infinity | 7.99 | air | stop |
| 15 | -16.394 | 4.66 | 1.84666 / 23.9 | element 8 |
| 16 | -37.366 | 0.15 | air | asphere |
| 17 | -201.177 | 7.04 | 1.60311 / 60.7 | element 9 |
| 18 | -23.231 | 0.15 | air | diffractive |
| 19 | -86.014 | 5.55 | 1.7725 / 49.6 | element 10 |
| 20 | -29.191 | 38.18752 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 16 | 0 | 2.10265E-05 | 1.79508E-08 | -1.59961E-11 | -1.82408E-13 | 2.10282E-16 |

Diffractive terms, in mm of light path at 0.5876 µm:

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 | C16 | C18 | C20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 18 | -0.000442491 | 3.53506E-07 | 3.46931E-11 | 2.27434E-12 | -2.17625E-15 | 9.09469E-18 | -2.48396E-20 | 9.80318E-23 | -1.9866E-24 | 8.60378E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.61 | mm | 0.0984 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive phase is printed as φ = (2π/λ)(C1 Y² + C2 Y⁴ + ...), so its coefficients are path
  lengths in mm.
- The surface has a grating of real, thin layers in the patent; only its phase is listed.
- The twin patent US6825979B2 prints the space behind surface 10 differently and has lost two minus
  signs; this one fits.
- The table was read by an AI from the text of the patent and traced before it was taken.
