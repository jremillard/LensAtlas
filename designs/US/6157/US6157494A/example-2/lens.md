# Zoom lens with fine grooves, 5 elements, 5.05 to 15 mm, f/2.8 to 3.8

- lens: US6157494A/example-2
- source: US6157494A
- example: Example 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.05 to 15
- f_number: 2.8 to 3.8
- half_field_deg: 31.2 to 11.55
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
| 1 | 5.05 | 2.8 | 31.2 | 0.317 | 9.42 | 7.063 | 4.917 | 7.041 | 1.0001 |
| 2 | 10.01 | 3.3 | 17 | 6.336 | 3.601 | 3.204 | 8.172 | 7.545 | 1.0003 |
| 3 | 15 | 3.8 | 11.55 | 9.022 | 0.716 | 0.5 | 10.826 | 7.795 | 1.0002 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.787 | 2.64 | 1.69400 / 56.29 | element 1 |
| 2 | 61.456 | d2 | air |  |
| 3 | 56.671 | 0.75 | 1.77250 / 49.60 | element 2 |
| 4 | 4.113 | 3.72 | air |  |
| 5 | -13.304 | 1.98 | 1.72250 / 29.23 | element 3 |
| 6 | -8.558 | d6 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | 12.064 | 2.4 | 1.66910 / 55.39 | element 4, asphere |
| 9 | 36.43166 | d9 | air | grooves on the rear face of element 4, asphere, diffractive |
| 10 | 17.082 | 2.37 | 1.56384 / 60.67 | element 5, asphere |
| 11 | -15.633 | d11 | air |  |
| 12 | infinity | 2.86 | 1.51633 / 64.14 | filter plate |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -2.8613E-04 | -3.8304E-05 | 2.5484E-06 | -1.2152E-07 |
| 8 | 0 | -1.4991E-04 | 1.3026E-05 | -8.1189E-07 | 4.5379E-08 |
| 9 | -1 | 1.5669E-08 | -1.9953E-09 | 1.5863E-09 | -5.8291E-11 |
| 10 | 0 | -2.6923E-04 | -3.0925E-06 | 1.8928E-07 | -4.4111E-09 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 9 | -3.97017E-03 | -5.8283E-05 | 1.1593E-05 | -7.6011E-07 | 3.4558E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05 | mm | 0.01 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 10.01 | mm | 0.02 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 15 | mm | 0.03 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent describes the grooves as a layer of zero thickness with the index 1001 and the Abbe
  number -3.45 between its surfaces 9 and 10 (ultra-high index method). The small difference between
  the two faces, times 1000, is the optical path. It is given here as a diffractive surface: C2 =
  1000 (c10 - c9) / 2 with c = 1/radius, and the higher terms in the same way, each face with its
  own conic constant and aspheric terms. The layer is dropped, so all surface numbers after it are
  one lower than in the patent. The focal length of the grooves is -1/(2 C2) = 125.94 mm; the patent
  prints 125.939 mm.
- `f_1`, `f_2` and `f_3` follow only with the grooves; programs that leave them out find other
  values.
- The patent does not print the distance of the image. The last thickness is calculated: 1.000,
  1.000 and 1.000 mm at the three positions. With real rays up to the full aperture the blur on the
  axis is at most 3 um. Both support the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
