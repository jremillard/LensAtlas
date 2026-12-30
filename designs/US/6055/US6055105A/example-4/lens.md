# Camera lens with a diffractive surface, 5.5 mm, f/2.6, example 4

- lens: US6055105A/example-4
- source: US6055105A
- example: Example 4 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.5
- f_number: 2.6
- wavelength_um: 0.5876
- reading: AI

## Description

A single lens for a small video camera by Matsushita. Fine grooves on its back face correct the
colors, which one kind of glass cannot do alone.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the design
  wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ / 0.5876 (λ in um).
  A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15 | 2.6 | 1.52538 / 56.66 | asphere |
| 2 | -2.69998 | 3.2 | air | diffractive, asphere |
| 3 | infinity | 1.8 | 1.51633 / 64.1 | filter or face plate, plane parallel |
| 4 | infinity | 1.242 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -1.73983E-02 | -7.96659E-04 |
| 2 | 0 | 8.04857E-04 | -1.66227E-04 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -8.06042E-03 | -9.70291E-04 | 9.91122E-05 | -1.13782E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.5 | mm | 0.25 | printed | F in the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The term D (A4) of surface 1 is printed as "-1.7.3983 x 10^-2" and read as -1.73983E-02.
- The patent describes the grooves as a layer without thickness with the index 5877 between two
  nearly equal faces (the "high refraction index method"). Here they are an ordinary diffractive
  surface on the second of these faces. Its terms are (5877 - 1) times the difference of the two
  faces, as a series in r.
- The radii are printed with five decimals. The power of the grooves is a small difference of two
  radii times 5877, so the rounding alone changes the focal length by up to 4 percent. The table
  gives 5.31 mm, the patent prints 5.5 mm.
- The patent does not print the distance of the image; the last thickness is the paraxial focus.
- How the table was proven: the focal length, and the rays of the full aperture, which meet within
  21 µm of the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
