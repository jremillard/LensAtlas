# Zoom lens with fine grooves, 7 elements, 5.05 to 15 mm, f/2.8 to 4.6

- lens: US6157494A/example-6
- source: US6157494A
- example: Example 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.05 to 15
- f_number: 2.8 to 4.6
- half_field_deg: 31.2 to 11.55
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
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d8 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.05 | 2.8 | 31.2 | 0.683 | 8.575 | 5.901 | 1.133 | 4.628 | 1.0004 |
| 2 | 10.01 | 3.6 | 17 | 6.267 | 2.991 | 2.796 | 2.226 | 6.54 | 1.0001 |
| 3 | 15 | 4.6 | 11.55 | 8.241 | 1.017 | 0.5 | 2.456 | 8.806 | 1.0002 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.589 | 2.5 | 1.48749 / 70.23 | element 1 |
| 2 | -209.683 | d2 | air |  |
| 3 | 33.659 | 0.75 | 1.76182 / 26.52 | element 2 |
| 4 | 5.211 | 3.11 | air |  |
| 5 | -20.653 | 0.75 | 1.48749 / 70.23 | element 3 |
| 6 | 6.14 | 2.5 | 1.76182 / 26.52 | element 4 |
| 7 | 53.052 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 6.178 | 2.9 | 1.66910 / 55.39 | element 5, asphere |
| 10 | -19.424194 | 0.94 | air | grooves on the rear face of element 5, asphere, diffractive |
| 11 | 11.049 | 0.7 | 1.84666 / 23.78 | element 6 |
| 12 | 4.597 | d12 | air |  |
| 13 | 15.992 | 1.6 | 1.62041 / 60.28 | element 7 |
| 14 | -26.128 | d14 | air |  |
| 15 | infinity | 2.86 | 1.51633 / 64.14 | filter plate |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -0.2184 | -5.5277E-04 | -1.5798E-05 | 9.1866E-07 | -4.7112E-08 |
| 10 | -1 | 1.5816E-07 | 1.0389E-08 | -3.2868E-09 | -1.5818E-10 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 10 | -2.05424E-03 | 9.923E-05 | -9.4304E-06 | 3.292E-07 | -1.796E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05 | mm | 0.01 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 10.01 | mm | 0.02 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 15 | mm | 0.03 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent describes the grooves as a layer of zero thickness with the index 1001 and the Abbe
  number -3.45 between its surfaces 10 and 11 (ultra-high index method). The small difference
  between the two faces, times 1000, is the optical path. It is given here as a diffractive surface:
  C2 = 1000 (c11 - c10) / 2 with c = 1/radius, and the higher terms in the same way, each face with
  its own conic constant and aspheric terms. The layer is dropped, so all surface numbers after it
  are one lower than in the patent. The focal length of the grooves is -1/(2 C2) = 243.40 mm; the
  patent prints 243.4 mm.
- `f_1`, `f_2` and `f_3` follow only with the grooves; programs that leave them out find other
  values.
- The patent does not print the distance of the image. The last thickness is calculated: 1.000,
  1.000 and 1.000 mm at the three positions. With real rays up to the full aperture the blur on the
  axis is at most 2 um. Both support the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
