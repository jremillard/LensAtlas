# Zoom lens with fine grooves, 9 elements, 5.05 to 50 mm, f/2.8 to 3.1

- lens: US6157494A/example-5
- source: US6157494A
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.05 to 50
- f_number: 2.8 to 3.1
- half_field_deg: 31.2 to 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for a small video or digital still camera. Four groups: the first and the
stop stand still, the second, negative one moves toward the image and does most of the zooming, the
third stands still and the fourth moves as well. 9 elements. Fine grooves on the rear face of a lens
of the third group correct the color errors, so few lenses are enough.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.05 | 2.8 | 31.2 | 1.146 | 26.383 | 5.37 | 9.552 | 0.9996 |
| 2 | 17.74 | 3.1 | 9.8 | 17.548 | 9.982 | 1.466 | 13.462 | 1.0031 |
| 3 | 50 | 3.1 | 3.5 | 26.34 | 1.169 | 0.8 | 14.122 | 1.01 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.9402 | 1 | 1.76182 / 26.52 | element 1 |
| 2 | 27.7968 | 7.628 | 1.48749 / 70.23 | element 2 |
| 3 | -1371.6113 | 0.15 | air |  |
| 4 | 25.0867 | 5.134 | 1.67790 / 50.72 | element 3 |
| 5 | 56.5248 | d5 | air |  |
| 6 | 37.0337 | 0.8 | 1.72000 / 46.04 | element 4 |
| 7 | 6.6567 | 5.137 | air |  |
| 8 | -17.2241 | 0.8 | 1.48749 / 70.23 | element 5 |
| 9 | 8.2991 | 2.76 | 1.76182 / 26.52 | element 6 |
| 10 | 27.3936 | d10 | air |  |
| 11 | infinity | 0.8 | air | stop |
| 12 | 12.1745 | 3.452 | 1.58913 / 61.14 | element 7, asphere |
| 13 | 93.784182 | d13 | air | grooves on the rear face of element 7, asphere, diffractive |
| 14 | 18.0601 | 0.801 | 1.74950 / 35.28 | element 8 |
| 15 | 5.6757 | 3.009 | 1.62041 / 60.29 | element 9 |
| 16 | -21.5212 | d16 | air |  |
| 17 | infinity | 3 | 1.51633 / 64.14 | filter plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 6.6419E-05 | -2.8229E-05 | 2.5591E-06 | -9.2077E-08 |
| 13 | -1 | -1.0012E-07 | -9.7044E-10 | -3.816E-10 | -5.3373E-11 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 13 | -1.29285E-03 | 1.29436E-04 | -2.19626E-05 | 2.0621E-06 | -7.7307E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05 | mm | 0.01 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 17.74 | mm | 0.035 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.1 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent describes the grooves as a layer of zero thickness with the index 1001 and the Abbe
  number -3.45 between its surfaces 13 and 14 (ultra-high index method). The small difference
  between the two faces, times 1000, is the optical path. It is given here as a diffractive surface:
  C2 = 1000 (c14 - c13) / 2 with c = 1/radius, and the higher terms in the same way, each face with
  its own conic constant and aspheric terms. The layer is dropped, so all surface numbers after it
  are one lower than in the patent. The focal length of the grooves is -1/(2 C2) = 386.74 mm; the
  patent prints 386.748 mm.
- `f_1`, `f_2` and `f_3` follow only with the grooves; programs that leave them out find other
  values.
- The patent does not print the distance of the image. The last thickness is calculated: 1.000,
  1.003 and 1.010 mm at the three positions. With real rays up to the full aperture the blur on the
  axis is at most 5 um. Both support the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
