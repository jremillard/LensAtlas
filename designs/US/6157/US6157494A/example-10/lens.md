# Zoom lens with fine grooves, 9 elements, 5.05 to 50 mm, f/2.8 to 4.6

- lens: US6157494A/example-10
- source: US6157494A
- example: Example 10, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.05 to 50
- f_number: 2.8 to 4.6
- half_field_deg: 31.2 to 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for a small video or digital still camera. Four groups: the first and the
stop stand still, the second, negative one moves toward the image and does most of the zooming, the
third and the fourth move as well. 9 elements. Fine grooves on the rear face of a lens of the third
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.05 | 2.8 | 31.2 | 0.8 | 23.09 | 11.969 | 1.165 | 5.065 | 1.0002 |
| 2 | 16.81 | 3.3 | 10.3 | 15.527 | 8.263 | 8.171 | 3.821 | 6.258 | 0.9995 |
| 3 | 50 | 4.6 | 3.5 | 22.787 | 1.203 | 0.8 | 12.553 | 4.797 | 0.9999 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.239 | 1 | 1.76182 / 26.52 | element 1 |
| 2 | 28.92 | 6.54 | 1.48749 / 70.23 | element 2 |
| 3 | 1436.854 | 0.15 | air |  |
| 4 | 29.776 | 4.2 | 1.65160 / 58.55 | element 3 |
| 5 | 108.921 | d5 | air |  |
| 6 | 58.876 | 0.8 | 1.74950 / 35.28 | element 4 |
| 7 | 7.824 | 5.7 | air |  |
| 8 | -24.279 | 0.8 | 1.48749 / 70.23 | element 5 |
| 9 | 9.757 | 3.18 | 1.76182 / 26.52 | element 6 |
| 10 | 53.946 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 7.958 | 2.6 | 1.58913 / 61.14 | element 7, asphere |
| 13 | -129.207984 | 2.53 | air | grooves on the rear face of element 7, asphere, diffractive |
| 14 | 11.069 | 0.8 | 1.76182 / 26.52 | element 8 |
| 15 | 5.725 | d15 | air |  |
| 16 | 7.802 | 3.2 | 1.48749 / 70.23 | element 9 |
| 17 | 224.014 | d17 | air | asphere |
| 18 | infinity | 3.7 | 1.51633 / 64.14 | filter plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -2.1431E-04 | 3.2636E-06 | -3.1615E-07 | 5.4824E-09 |
| 13 | -1 | -1.9779E-07 | -2.2247E-09 | 1.7178E-10 | -6.7101E-12 |
| 17 | 0 | 2.0017E-04 | -1.8293E-06 | 1.2068E-07 | -2.5837E-09 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 13 | -1.2787E-03 | -2.267E-05 | 5.1411E-06 | -3.3323E-07 | 7.031E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05 | mm | 0.01 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 16.81 | mm | 0.034 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.1 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent describes the grooves as a layer of zero thickness with the index 1001 and the Abbe
  number -3.45 between its surfaces 13 and 14 (ultra-high index method). The small difference
  between the two faces, times 1000, is the optical path. It is given here as a diffractive surface:
  C2 = 1000 (c14 - c13) / 2 with c = 1/radius, and the higher terms in the same way, each face with
  its own conic constant and aspheric terms. The layer is dropped, so all surface numbers after it
  are one lower than in the patent. The focal length of the grooves is -1/(2 C2) = 391.02 mm; the
  patent prints 391.025 mm.
- `f_1`, `f_2` and `f_3` follow only with the grooves; programs that leave them out find other
  values.
- The patent does not print the distance of the image. The last thickness is calculated: 1.000,
  1.000 and 1.000 mm at the three positions. With real rays up to the full aperture the blur on the
  axis is at most 2 um. Both support the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
