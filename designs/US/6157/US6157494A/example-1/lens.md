# Zoom lens with fine grooves, 5 elements, 5.56 to 15.75 mm, f/2.8 to 4.1

- lens: US6157494A/example-1
- source: US6157494A
- example: Example 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.56 to 15.75
- f_number: 2.8 to 4.1
- half_field_deg: 28.85 to 11
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for a small video or digital still camera. Four groups: the first and the
stop stand still, the second, negative one moves toward the image and does most of the zooming, the
third and the fourth move as well. 5 elements. Fine grooves on the rear face of a lens of the third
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
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d7 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.56 | 2.8 | 28.85 | 0.862 | 11.477 | 4.411 | 3.309 | 4.112 | 1.0003 |
| 2 | 9 | 3.2 | 18.8 | 6.719 | 5.82 | 2.984 | 3.329 | 5.419 | 1.0002 |
| 3 | 15.75 | 4.1 | 11 | 10.548 | 1.591 | 0.5 | 3.438 | 7.994 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.119 | 2.22 | 1.48749 / 70.23 | element 1 |
| 2 | 137.558 | d2 | air |  |
| 3 | 52.305 | 0.84 | 1.77250 / 49.60 | element 2 |
| 4 | 4.848 | 2 | air |  |
| 5 | 12.784 | 1.71 | 1.80518 / 25.42 | element 3 |
| 6 | 35.162 | d6 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | 6.073 | 1.82 | 1.69680 / 55.53 | element 4 |
| 9 | 26.059783 | d9 | air | grooves on the rear face of element 4, diffractive |
| 10 | 52.926 | 2.5 | 1.63980 / 34.46 | element 5, asphere |
| 11 | -321.441 | d11 | air |  |
| 12 | infinity | 3.2 | 1.51633 / 64.14 | filter plate |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -3.9503E-04 | -1.9327E-05 | 3.1437E-07 | -2.494E-08 |
| 10 | 0 | -1.588E-03 | 9.7826E-06 | -1.1786E-05 | 4.8219E-07 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 9 | -4.62625E-03 | 4.4163E-05 | 3.55007E-05 | -6.21099E-06 | 3.33155E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.56 | mm | 0.011 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 9 | mm | 0.018 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 15.75 | mm | 0.032 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent describes the grooves as a layer of zero thickness with the index 1001 and the Abbe
  number -3.45 between its surfaces 9 and 10 (ultra-high index method). The small difference between
  the two faces, times 1000, is the optical path. It is given here as a diffractive surface: C2 =
  1000 (c10 - c9) / 2 with c = 1/radius, and the higher terms in the same way, each face with its
  own conic constant and aspheric terms. The layer is dropped, so all surface numbers after it are
  one lower than in the patent. The focal length of the grooves is -1/(2 C2) = 108.08 mm; the patent
  prints 108.079 mm.
- `f_1`, `f_2` and `f_3` follow only with the grooves; programs that leave them out find other
  values.
- The patent does not print the distance of the image. The last thickness is calculated: 1.000,
  1.000 and 1.000 mm at the three positions. With real rays up to the full aperture the blur on the
  axis is at most 5 um. Both support the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
