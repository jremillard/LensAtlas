# Zoom lens with fine grooves, 8 elements, 5.05 to 30 mm, f/2.8 to 4.9

- lens: US6157494A/example-8
- source: US6157494A
- example: Example 8, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.05 to 30
- f_number: 2.8 to 4.9
- half_field_deg: 31.2 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for a small video or digital still camera. Four groups: the first and the
stop stand still, the second, negative one moves toward the image and does most of the zooming, the
third and the fourth move as well. 8 elements. Fine grooves on the rear face of a lens of the third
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
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d9 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.05 | 2.8 | 31.2 | 0.537 | 14.212 | 8.047 | 1.5 | 4.916 | 1 |
| 2 | 13.5 | 3.7 | 12.75 | 8.962 | 5.76 | 3.458 | 3.229 | 7.703 | 0.9997 |
| 3 | 30 | 4.9 | 5.8 | 13.985 | 0.856 | 0.5 | 2.671 | 11.3 | 0.9993 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.487 | 0.7 | 1.76182 / 26.52 | element 1 |
| 2 | 11.553 | 6.04 | 1.62374 / 47.10 | element 2 |
| 3 | -1112.142 | d3 | air |  |
| 4 | 41.383 | 0.75 | 1.77250 / 49.60 | element 3 |
| 5 | 8.014 | 5.35 | air |  |
| 6 | -11.784 | 0.75 | 1.48749 / 70.23 | element 4 |
| 7 | 11.122 | 2.3 | 1.84666 / 23.78 | element 5 |
| 8 | 38.191 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 5.673 | 2.63 | 1.66910 / 55.39 | element 6, asphere |
| 11 | 38.617 | 1.66 | air | asphere |
| 12 | 7.49995 | 0.8 | 1.84666 / 23.78 | grooves on the rear face of element 7, asphere, diffractive |
| 13 | 3.993 | d13 | air |  |
| 14 | 6.904 | 1.91 | 1.48749 / 70.23 | element 8 |
| 15 | -67.986 | d15 | air |  |
| 16 | infinity | 2.86 | 1.51633 / 64.14 | filter plate |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -4.0867E-04 | 3.8997E-06 | -1.1355E-06 | 2.7725E-08 |
| 11 | 0 | -5.9327E-05 | 4.5459E-06 | 3.1078E-08 | 2.256E-10 |
| 12 | -1 | -1.0951E-07 | -8.2125E-09 | -6.3957E-10 | 1.9025E-11 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 12 | -1.36888E-03 | -6.474E-05 | 1.22408E-05 | -1.78293E-06 | 8.2315E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05 | mm | 0.01 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 13.5 | mm | 0.027 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 30 | mm | 0.06 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent describes the grooves as a layer of zero thickness with the index 1001 and the Abbe
  number -3.45 between its surfaces 12 and 13 (ultra-high index method). The small difference
  between the two faces, times 1000, is the optical path. It is given here as a diffractive surface:
  C2 = 1000 (c13 - c12) / 2 with c = 1/radius, and the higher terms in the same way, each face with
  its own conic constant and aspheric terms. The layer is dropped, so all surface numbers after it
  are one lower than in the patent. The focal length of the grooves is -1/(2 C2) = 365.26 mm; the
  patent prints 365.262 mm.
- `f_1`, `f_2` and `f_3` follow only with the grooves; programs that leave them out find other
  values.
- The patent does not print the distance of the image. The last thickness is calculated: 1.000,
  1.000 and 0.999 mm at the three positions. With real rays up to the full aperture the blur on the
  axis is at most 5 um. Both support the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
