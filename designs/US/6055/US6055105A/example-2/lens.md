# Camera lens with a diffractive surface, 6.7 mm, f/2.7, example 2

- lens: US6055105A/example-2
- source: US6055105A
- example: Example 2 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.7
- f_number: 2.7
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
- Half field: 19.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.9 | 2.7 | 1.52538 / 56.66 | asphere |
| 2 | -2.99998 | 4.8 | air | diffractive, asphere |
| 3 | infinity | 1.8 | 1.51633 / 64.1 | filter or face plate, plane parallel |
| 4 | infinity | 1.435 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -1.01884E-02 | -2.30851E-03 |
| 2 | 0 | 6.6123E-04 | -1.83991E-04 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -6.52893E-03 | -7.96749E-04 | -5.03782E-05 | -4.89792E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.7 | mm | 0.08 | printed | F in the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the term D (A4) of surface 3 is printed as -6.61230E-04 and taken as
  +6.61230E-04, because surface 2, the other face of the same thin layer, has +6.61273E-04. The two
  must be nearly equal.
- The patent describes the grooves as a layer without thickness with the index 5877 between two
  nearly equal faces (the "high refraction index method"). Here they are an ordinary diffractive
  surface on the second of these faces. Its terms are (5877 - 1) times the difference of the two
  faces, as a series in r.
- The radii are printed with five decimals. The power of the grooves is a small difference of two
  radii times 5877, so the rounding alone changes the focal length by up to 3 percent. The table
  gives 6.72 mm, the patent prints 6.7 mm.
- The patent does not print the distance of the image; the last thickness is the paraxial focus.
- How the table was proven: the focal length, and the rays of the full aperture, which meet within
  30 µm of the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
