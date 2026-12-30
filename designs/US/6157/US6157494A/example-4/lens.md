# Zoom lens with fine grooves, 9 elements, 5.05 to 50 mm, f/2.8 to 3.7

- lens: US6157494A/example-4
- source: US6157494A
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.05 to 50
- f_number: 2.8 to 3.7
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d13 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.05 | 2.8 | 31.2 | 1.424 | 20.24 | 4.312 | 2.827 | 10.736 | 1.0009 |
| 2 | 18 | 3.4 | 9.65 | 13.769 | 7.895 | 2.144 | 0.8 | 14.912 | 1.0106 |
| 3 | 50 | 3.7 | 3.5 | 20.502 | 1.162 | 0.908 | 0.927 | 16.041 | 1.0107 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.854 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 25.354 | 5.69 | 1.60311 / 60.64 | element 2 |
| 3 | 371.676 | 0.15 | air |  |
| 4 | 22.753 | 4.14 | 1.58913 / 61.14 | element 3 |
| 5 | 54.692 | d5 | air |  |
| 6 | 47.476 | 0.8 | 1.74400 / 44.78 | element 4 |
| 7 | 6.022 | 4.74 | air |  |
| 8 | -18.579 | 0.8 | 1.51742 / 52.43 | element 5 |
| 9 | 7.521 | 2.67 | 1.84666 / 23.78 | element 6 |
| 10 | 21.926 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 10.854 | 3.55 | 1.58913 / 61.14 | element 7, asphere |
| 13 | 48.415478 | d13 | air | grooves on the rear face of element 7, asphere, diffractive |
| 14 | 26.346 | 0.8 | 1.74950 / 35.28 | element 8 |
| 15 | 5.731 | 3 | 1.62230 / 53.19 | element 9 |
| 16 | -15.142 | d16 | air |  |
| 17 | infinity | 3 | 1.51633 / 64.14 | filter plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -7.3866E-07 | -2.0618E-05 | 1.6837E-06 | -6.604E-08 |
| 13 | -1 | -8.7129E-08 | -4.8959E-09 | 1.3102E-10 | -5.1545E-11 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 13 | -1.68889E-03 | 1.17217E-04 | -1.27571E-05 | 9.7578E-07 | -4.2529E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05 | mm | 0.01 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.036 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.1 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent describes the grooves as a layer of zero thickness with the index 1001 and the Abbe
  number -3.45 between its surfaces 13 and 14 (ultra-high index method). The small difference
  between the two faces, times 1000, is the optical path. It is given here as a diffractive surface:
  C2 = 1000 (c14 - c13) / 2 with c = 1/radius, and the higher terms in the same way, each face with
  its own conic constant and aspheric terms. The layer is dropped, so all surface numbers after it
  are one lower than in the patent. The focal length of the grooves is -1/(2 C2) = 296.05 mm; the
  patent prints 296.072 mm.
- `f_1`, `f_2` and `f_3` follow only with the grooves; programs that leave them out find other
  values.
- The patent does not print the distance of the image. The last thickness is calculated: 1.001,
  1.011 and 1.011 mm at the three positions. With real rays up to the full aperture the blur on the
  axis is at most 4 um. Both support the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
