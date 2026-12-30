# Zoom lens with fine grooves, 7 elements, 5.05 to 30 mm, f/2.8 to 4.3

- lens: US6157494A/example-3
- source: US6157494A
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.05 to 30
- f_number: 2.8 to 4.3
- half_field_deg: 31.2 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for a small video or digital still camera. Four groups: the first and the
stop stand still, the second, negative one moves toward the image and does most of the zooming, the
third and the fourth move as well. 7 elements. Fine grooves on the rear face of a lens of the third
group correct the color errors, so few lenses are enough.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ /
  0.5876 (λ in um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.05 | 2.8 | 31.2 | 0.5 | 14.723 | 7.073 | 2.369 | 9.533 | 1.0003 |
| 2 | 15 | 3.3 | 11.55 | 10.719 | 4.505 | 4.184 | 3.077 | 11.615 | 0.9994 |
| 3 | 30 | 4.3 | 5.8 | 14.467 | 0.756 | 0.545 | 5.416 | 13.114 | 1.0004 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.496 | 0.8 | 1.84666 / 23.78 | element 1 |
| 2 | 13.251 | 1.01 | air |  |
| 3 | 13.938 | 5.81 | 1.67003 / 47.23 | element 2 |
| 4 | -1231.212 | d4 | air |  |
| 5 | 66.818 | 0.75 | 1.77250 / 49.60 | element 3 |
| 6 | 5.685 | 3.23 | air |  |
| 7 | 235.231 | 0.75 | 1.48749 / 70.23 | element 4 |
| 8 | 7.631 | 2.37 | 1.72250 / 29.23 | element 5 |
| 9 | 25.289 | d9 | air | asphere |
| 10 | infinity | d10 | air | stop |
| 11 | 10.026 | 2.2 | 1.69400 / 56.29 | element 6, asphere |
| 12 | 49.493876 | d12 | air | grooves on the rear face of element 6, asphere, diffractive |
| 13 | -11.646 | 1.65 | 1.56384 / 60.67 | element 7, asphere |
| 14 | -6.579 | d14 | air |  |
| 15 | infinity | 2.86 | 1.51633 / 64.14 | filter plate |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -1.4081E-04 | -1.0162E-05 | 4.2071E-07 | -1.0489E-08 |
| 11 | -0.2184 | -9.2445E-05 | -6.629E-06 | 4.8447E-07 | -6.8248E-09 |
| 12 | -1 | -6.0421E-08 | -1.7428E-09 | 1.7086E-11 | -2.2958E-11 |
| 13 | 0 | -6.9203E-04 | -5.289E-06 | -3.6556E-07 | 3.311E-09 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 12 | -3.89763E-03 | 6.37946E-05 | -3.9879E-06 | -1.21845E-08 | 9.291E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05 | mm | 0.01 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 15 | mm | 0.03 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 30 | mm | 0.06 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the power of ten of A8 of its surface 13 without its minus sign.
- The patent describes the grooves as a layer of zero thickness with the index 1001 and the Abbe
  number -3.45 between its surfaces 12 and 13 (ultra-high index method). The small difference
  between the two faces, times 1000, is the optical path. It is given here as a diffractive surface:
  C2 = 1000 (c13 - c12) / 2 with c = 1/radius, and the higher terms in the same way, each face with
  its own conic constant and aspheric terms. The layer is dropped, so all surface numbers after it
  are one lower than in the patent. The focal length of the grooves is -1/(2 C2) = 128.28 mm; the
  patent prints 128.283 mm.
- `f_1`, `f_2` and `f_3` follow only with the grooves; programs that leave them out find other
  values.
- The patent does not print the distance of the image. The last thickness is calculated: 1.000,
  0.999 and 1.000 mm at the three positions. With real rays up to the full aperture the blur on the
  axis is at most 5 um. Both support the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
