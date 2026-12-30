# Zoom lens with a diffractive surface, 3.8 to 4.5 mm, example 8

- lens: US6055105A/example-8
- source: US6055105A
- example: Example 8 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 3.8 to 4.5
- f_number: 2.8 to 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of two elements for a small video camera by Matsushita, a negative one in front and a
positive one behind it. Fine grooves on the back face of the second lens correct the colors, which
one kind of glass cannot do alone. The space between the lenses changes the focal length.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | d2 | image distance | focal length | F-number | half field (deg) |
|---|---|---|---|---|---|
| 1 | 3.9 | 2.875 | 3.8 | 2.8 | 33.3 |
| 2 | 2.77 | 3.416 | 4.5 | 2.9 | 26.65 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15 | 1.2 | 1.588066 / 62.35 | asphere |
| 2 | 2.762 | d2 | air |  |
| 3 | 2.96 | 3.5 | 1.52538 / 56.66 | asphere |
| 4 | -5.96588 | 1 | air | diffractive, asphere |
| 5 | infinity | 1.8 | 1.51633 / 64.1 | filter or face plate, plane parallel |
| 6 | infinity | image distance | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.63938E-03 | 4.30575E-04 | -4.02597E-05 |
| 3 | -2.70774 | 1.14893E-02 | -7.02693E-05 | 0 |
| 4 | 0 | 1.27486E-02 | 8.73036E-04 | 2.92723E-04 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 4 | -9.90547E-03 | -7.96327E-04 | -3.86827E-04 | 9.38959E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.8 | mm | 0.06 | printed | variable values, text.md |
| f_2 | focal length | position 2 | 4.5 | mm | 0.06 | printed | variable values, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length of the first setting is printed as ".8"; the table of the settings has 3.8.
- The patent describes the grooves as a layer without thickness with the index 5877 between two
  nearly equal faces (the "high refraction index method"). Here they are an ordinary diffractive
  surface on the second of these faces. Its terms are (5877 - 1) times the difference of the two
  faces, as a series in r.
- The radii are printed with five decimals. The power of the grooves is a small difference of two
  radii times 5877, so the rounding alone changes the focal length by up to 1 percent. The table
  gives 3.76 mm, the patent prints 3.8 mm.
- The patent does not print the distance of the image; the last thickness is the paraxial focus.
- How the table was proven: the focal length, and the rays of the full aperture, which meet within 7
  µm of the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
