# Camera lens, 7 elements, 51.5 mm, f/1.46

- lens: US6791754B2/example-2
- source: US6791754B2
- example: Example 2 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.5
- f_number: 1.46
- half_field_deg: 22.785
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system having a diffractive optical
element, and optical apparatus". It has 7 elements with spherical surfaces only. The focal length is
51.5 mm at f/1.46, with a half field of 22.785 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 587.6 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.785 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.061 | 4.15 | 1.78 / 50 | element 1 |
| 2 | 243.413 | 0.1 | air |  |
| 3 | 30.828 | 3.68 | 1.885 / 41 | element 2 |
| 4 | 45.316 | 1.98 | air |  |
| 5 | 57.891 | 3.4 | 1.6507 / 31.8 | element 3 |
| 6 | 20.182 | 5.87 | air |  |
| 7 | infinity | 10.63 | air | stop |
| 8 | -19.29 | 3.4 | 1.79528 / 28.1 | element 4 |
| 9 | 131.601 | 6.77 | 1.79558 / 48.3 | element 5 |
| 10 | -32.35 | 0.1 | air | diffractive |
| 11 | -106.926 | 5.26 | 1.8843 / 40.4 | element 6 |
| 12 | -36.06 | 0.1 | air |  |
| 13 | 82.121 | 3.6 | 1.885 / 41 | element 7 |
| 14 | 455.723 | 38.00331 | air | to the image |

Materials are index / Abbe number.

Diffractive terms, in mm of light path at 0.5876 µm:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 10 | -0.0002525 | 4.0128E-07 | -4.5374E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.5 | mm | 0.206 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive phase is printed as φ = (2π/λ)(C1 Y² + C2 Y⁴ + ...), so its coefficients are path
  lengths in mm.
- The surface has a grating of real, thin layers in the patent; only its phase is listed.
- The table was read by an AI from the text of the patent and traced before it was taken.
