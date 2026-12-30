# Helmet eyepiece with a diffractive face and a thick glass path to the side of the head, f = 31.5 mm, example 3

- lens: US6980365B2/table-3
- source: US6980365B2
- example: Example 3, Table 3, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31.4555
- wavelength_um: 0.546
- reading: AI

## Description

A magnifier by 3M that shows a tiny screen beside the temple to the eye. A lens, a long block of
plastic or glass that carries the light sideways, and a second lens. One face carries a diffractive
pattern that removes the color error. The table runs from the eye to the screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm (e line). The patent prints only the names of the materials. With
  the e-line index of acrylic the printed focal lengths of both lenses follow.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + … in mm at the design
  wavelength of 0.546 um, first order, so in radians 2π φ / 0.000546. At another wavelength λ the
  path is φ λ / 0.546. A negative C2 focuses.

## System

- Object at a distance of -1045.84 from surface 1.
- Stop: surface 1.
- Aperture: 6.372 mm diameter at the stop.
- Field: object heights up to 160.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 25 | air | pupil of the eye, stop |
| 2 | 23.3136 | 3.5 | 1.49354 / 57.4 (acrylic) | asphere, diffractive |
| 3 | infinity | 34 | 1.5352 / 55.8 (glass 533558) |  |
| 4 | infinity | 3.5 | 1.49354 / 57.4 (acrylic) |  |
| 5 | -21.0877 | 7.67 | air | asphere |
| 6 | infinity | 1 | 1.51872 / 64.2 (BSC7) |  |
| 7 | infinity | 2.6 | air |  |
| 8 | infinity | 0.7 | 1.51872 / 64.2 (BSC7) |  |
| 9 | infinity | 0.00187 | air |  |

Materials are index at 546.1 nm / Abbe number. Names as printed.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1 | 1.4796E-05 | -9.7462E-07 | 3.1044E-08 | -3.3642E-10 | -2.0677E-12 | 4.4089E-14 |
| 5 | 0 | 1.1792E-04 | -1.9097E-06 | 3.9462E-08 | -4.0048E-10 | 4.3344E-13 | 1.5072E-14 |

| surface | C2 | C4 |
|---|---|---|
| 2 | -6.95283E-04 | 8.69104E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.4555 | mm | 0.126 | printed | table |
| magnification | magnification | from the virtual picture to the screen, upright | 0.0305 |  | 0.000122 | printed | table |
| front_lens | focal length of the first lens |  | 44.306 | mm | 0.177 | printed | table |
| second_lens | focal length of the second lens |  | 42.707 | mm | 0.171 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The virtual picture is about 1 m in front of the eye. The table runs from the eye to the screen.
  So the light that comes in runs together toward that picture, 1 m behind the first surface, and
  the object distance is negative.
- The diffractive face is given in the way of the program Zemax: a phase of -800 ρ² + 100 ρ⁴ radians
  with ρ = r/10 mm. It is changed to an optical path here.
- Aspheric terms D, E, F, G, H, I are taken as r⁴ to r¹⁴. The light meets on the screen with them.
- The table was read by an AI from the text of the patent and traced before it was taken.
