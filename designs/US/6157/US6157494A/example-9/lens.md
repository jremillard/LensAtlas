# Zoom lens with fine grooves, 10 elements, 5.05 to 50 mm, f/2.8 to 3.4

- lens: US6157494A/example-9
- source: US6157494A
- example: Example 9, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.05 to 50
- f_number: 2.8 to 3.4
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
| 1 | 5.05 | 2.8 | 31.2 | 1.064 | 27.338 | 3.73 | 3.409 | 8.268 | 0.9996 |
| 2 | 16.02 | 3.1 | 10.8 | 17.129 | 11.173 | 2.753 | 1.301 | 11.402 | 1 |
| 3 | 50 | 3.4 | 3.5 | 27.067 | 1.335 | 0.8 | 2.384 | 12.272 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.635 | 1 | 1.76182 / 26.52 | element 1 |
| 2 | 29.948 | 6.67 | 1.48749 / 70.23 | element 2 |
| 3 | -1100.504 | 0.15 | air |  |
| 4 | 26.199 | 4.36 | 1.65160 / 58.55 | element 3 |
| 5 | 59.301 | d5 | air |  |
| 6 | 34.443 | 0.8 | 1.76200 / 40.10 | element 4 |
| 7 | 7.006 | 5.56 | air |  |
| 8 | -21.202 | 0.8 | 1.48749 / 70.23 | element 5 |
| 9 | 8.694 | 3.03 | 1.76182 / 26.52 | element 6 |
| 10 | 32.188 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 12.905 | 2.6 | 1.58913 / 61.14 | element 7, asphere |
| 13 | -1002.302408 | 0.15 | air | grooves on the rear face of element 7, asphere, diffractive |
| 14 | 9.956 | 1.73 | 1.76182 / 26.52 | element 8 |
| 15 | 8.393 | d15 | air |  |
| 16 | 16.771 | 0.9 | 1.76182 / 26.52 | element 9 |
| 17 | 6.665 | 3.2 | 1.58904 / 53.20 | element 10 |
| 18 | -21.488 | d18 | air |  |
| 19 | infinity | 3.7 | 1.51633 / 64.14 | filter plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -5.0985E-07 | -1.6417E-05 | 1.5718E-06 | -5.8913E-08 |
| 13 | -1 | -3.0929E-08 | -1.3976E-08 | 3.8705E-10 | 1.8746E-11 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 13 | -9.80054E-04 | 6.3672E-05 | -1.1636E-05 | 1.12745E-06 | -4.2789E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05 | mm | 0.01 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 16.02 | mm | 0.032 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.1 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the power of ten of A4 of its surface 13 without its minus sign.
- The patent prints "d" in place of "n" in front of the index 1.58904 of element 11.
- The patent describes the grooves as a layer of zero thickness with the index 1001 and the Abbe
  number -3.45 between its surfaces 13 and 14 (ultra-high index method). The small difference
  between the two faces, times 1000, is the optical path. It is given here as a diffractive surface:
  C2 = 1000 (c14 - c13) / 2 with c = 1/radius, and the higher terms in the same way, each face with
  its own conic constant and aspheric terms. The layer is dropped, so all surface numbers after it
  are one lower than in the patent. The focal length of the grooves is -1/(2 C2) = 510.18 mm; the
  patent prints 510.176 mm.
- `f_1`, `f_2` and `f_3` follow only with the grooves; programs that leave them out find other
  values.
- The patent does not print the distance of the image. The last thickness is calculated: 1.000,
  1.000 and 1.000 mm at the three positions. With real rays up to the full aperture the blur on the
  axis is at most 4 um. Both support the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
