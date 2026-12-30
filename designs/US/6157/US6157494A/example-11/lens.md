# Zoom lens with fine grooves, 10 elements, 5.048 to 50 mm, f/2.8 to 3.6

- lens: US6157494A/example-11
- source: US6157494A
- example: Example 11, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.048 to 50
- f_number: 2.8 to 3.6
- half_field_deg: 31.2 to 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for a small video or digital still camera. Four groups: the first and the
stop stand still, the second, negative one moves toward the image and does most of the zooming, the
third and the fourth move as well. 10 elements. Fine grooves on the rear face of a lens of the third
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
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d15 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.048 | 2.8 | 31.2 | 1.555 | 20.386 | 4.696 | 1.729 | 7.254 | 1.0007 |
| 2 | 17 | 3.6 | 10.2 | 12.731 | 9.129 | 0.982 | 2.644 | 10.085 | 1.0009 |
| 3 | 50 | 3.6 | 3.5 | 20.93 | 1.111 | 0.8 | 5.033 | 7.796 | 1.0007 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.625 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 27.359 | 6.68 | 1.62041 / 60.29 | element 2 |
| 3 | 723.216 | 0.15 | air |  |
| 4 | 23.586 | 4.96 | 1.62041 / 60.29 | element 3 |
| 5 | 60.971 | d5 | air |  |
| 6 | 56.592 | 0.8 | 1.74400 / 44.78 | element 4 |
| 7 | 6.531 | 4.99 | air |  |
| 8 | -26.567 | 0.8 | 1.51454 / 54.71 | element 5 |
| 9 | 8.019 | 2.7 | 1.84666 / 23.78 | element 6 |
| 10 | 20.353 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 9.523 | 2.5 | 1.58913 / 61.14 | element 7, asphere |
| 13 | 13.217407 | 1.03 | air | grooves on the rear face of element 7, asphere, diffractive |
| 14 | 30.204 | 2.5 | 1.69100 / 54.82 | element 8 |
| 15 | -21.795 | d15 | air |  |
| 16 | 13.333 | 0.8 | 1.74000 / 28.28 | element 9 |
| 17 | 5.176 | 3 | 1.58913 / 61.14 | element 10 |
| 18 | 62.088 | d18 | air |  |
| 19 | infinity | 3 | 1.51633 / 64.14 | filter plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -9.1441E-05 | -1.8334E-05 | 1.0501E-06 | -2.2216E-08 |
| 13 | -1 | 1.8535E-08 | 1.2694E-09 | -4.4852E-10 | -1.0217E-10 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 13 | -9.70211E-04 | 9.0755E-05 | -1.36874E-05 | 9.0822E-07 | -2.293E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.048 | mm | 0.01 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.034 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.1 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the power of ten of A10 of its surface 14 without its minus sign.
- The patent describes the grooves as a layer of zero thickness with the index 1001 and the Abbe
  number -3.45 between its surfaces 13 and 14 (ultra-high index method). The small difference
  between the two faces, times 1000, is the optical path. It is given here as a diffractive surface:
  C2 = 1000 (c14 - c13) / 2 with c = 1/radius, and the higher terms in the same way, each face with
  its own conic constant and aspheric terms. The layer is dropped, so all surface numbers after it
  are one lower than in the patent. The focal length of the grooves is -1/(2 C2) = 515.35 mm; the
  patent prints 514.693 mm.
- `f_1`, `f_2` and `f_3` follow only with the grooves; programs that leave them out find other
  values.
- The patent does not print the distance of the image. The last thickness is calculated: 1.001,
  1.001 and 1.001 mm at the three positions. With real rays up to the full aperture the blur on the
  axis is at most 5 um. Both support the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
