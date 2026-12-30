# Camera lens with a diffractive surface, 3.7 mm, f/2.9, example 6

- lens: US6055105A/example-6
- source: US6055105A
- example: Example 6 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of two elements for a small video camera by Matsushita, a negative one in front and a
positive one behind it. Fine grooves on both faces of the second lens correct the colors, which one
kind of glass cannot do alone.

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
- Half field: 32.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.52538 / 56.66 | asphere |
| 2 | 2.762 | 3.7 | air |  |
| 3 | 2.4557 | 3.5 | 1.52538 / 56.66 | diffractive, asphere |
| 4 | -10.7377 | 1 | air | diffractive, asphere |
| 5 | infinity | 1.8 | 1.51633 / 64.1 | filter or face plate, plane parallel |
| 6 | infinity | 2.654 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 9.34875E-04 | 2.21302E-04 | -3.1051E-05 |
| 3 | -0.72351 | 2.87854E-03 | 7.61648E-04 | 0 |
| 4 | 0 | 1.9868E-02 | 9.63528E-04 | 2.10456E-03 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 3 | 0.00000E+00 | -3.52560E-04 | 3.87816E-04 | 0.00000E+00 |
| 4 | -1.19759E-02 | 1.09730E-03 | -2.18643E-03 | -4.27240E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.044 | printed | F in the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent describes the grooves as a layer without thickness with the index 5877 between two
  nearly equal faces (the "high refraction index method"). Here they are an ordinary diffractive
  surface on the second of these faces. Its terms are (5877 - 1) times the difference of the two
  faces, as a series in r.
- The radii are printed with five decimals. The power of the grooves is a small difference of two
  radii times 5877, so the rounding alone changes the focal length by up to 1 percent. The table
  gives 3.71 mm, the patent prints 3.7 mm.
- The patent does not print the distance of the image; the last thickness is the paraxial focus.
- How the table was proven: the focal length, and the rays of the full aperture, which meet within 1
  µm of the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
