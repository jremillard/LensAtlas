# Zoom lens with fine grooves, 8 elements, 5.05 to 30 mm, f/2.8 to 4

- lens: US6157494A/example-7
- source: US6157494A
- example: Example 7, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.05 to 30
- f_number: 2.8 to 4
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
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.05 | 2.8 | 31.2 | 0.51 | 16.869 | 6.305 | 1.518 | 5.304 | 1.0001 |
| 2 | 14.9 | 3.8 | 11.6 | 10.308 | 6.871 | 1.362 | 3.778 | 8.087 | 1.0001 |
| 3 | 30 | 4 | 5.8 | 16.58 | 0.799 | 0.5 | 3.856 | 8.871 | 0.9999 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.881 | 0.75 | 1.76182 / 26.52 | element 1 |
| 2 | 13.702 | 2.71 | air |  |
| 3 | 15.619 | 4.63 | 1.62280 / 57.05 | element 2 |
| 4 | -89.688 | d4 | air |  |
| 5 | 218.292 | 0.75 | 1.77250 / 49.60 | element 3 |
| 6 | 8.941 | 3.39 | air |  |
| 7 | -14.544 | 0.75 | 1.48749 / 70.23 | element 4 |
| 8 | 13.259 | 2.5 | 1.84666 / 23.78 | element 5 |
| 9 | 67.377 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 5.905 | 3.82 | 1.66910 / 55.39 | element 6, asphere |
| 12 | 52.685181 | 0.99 | air | grooves on the rear face of element 6, asphere, diffractive |
| 13 | 7.62 | 0.7 | 1.84666 / 23.78 | element 7 |
| 14 | 3.932 | d14 | air |  |
| 15 | 7.289 | 1.6 | 1.56384 / 60.67 | element 8 |
| 16 | -2588.42 | d16 | air |  |
| 17 | infinity | 2.86 | 1.51633 / 64.14 | filter plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -3.495E-04 | -8.423E-07 | -1.0159E-06 | 2.1001E-08 |
| 12 | -1 | -4.6107E-06 | 3.0611E-07 | -1.8674E-08 | 1.1957E-09 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 12 | -1.63154E-03 | 7.12E-05 | -4.59E-06 | 1.28E-07 | -3.04E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05 | mm | 0.01 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 14.9 | mm | 0.03 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 30 | mm | 0.06 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints -3.0152E-07 for A6 of its surface 13. The minus sign is wrong: the grooves
  follow from the small difference to surface 12, which has 3.0611E-07, and the signs of the other
  terms are the same on both faces. With +3.0152E-07 all rays up to the full aperture meet within
  0.002 mm, as printed they miss by up to 8 mm along the axis.
- The patent describes the grooves as a layer of zero thickness with the index 1001 and the Abbe
  number -3.45 between its surfaces 12 and 13 (ultra-high index method). The small difference
  between the two faces, times 1000, is the optical path. It is given here as a diffractive surface:
  C2 = 1000 (c13 - c12) / 2 with c = 1/radius, and the higher terms in the same way, each face with
  its own conic constant and aspheric terms. The layer is dropped, so all surface numbers after it
  are one lower than in the patent. The focal length of the grooves is -1/(2 C2) = 306.46 mm; the
  patent prints 306.458 mm.
- `f_1`, `f_2` and `f_3` follow only with the grooves; programs that leave them out find other
  values.
- The patent does not print the distance of the image. The last thickness is calculated: 1.000,
  1.000 and 1.000 mm at the three positions. With real rays up to the full aperture the blur on the
  axis is at most 2 um. Both support the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
