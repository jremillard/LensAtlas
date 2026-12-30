# Zoom lens, 5 elements, 36.2 to 86.77 mm, f/4.67 to 9.01

- lens: US5982544A/example-1
- source: US5982544A
- example: EXAMPLE 1 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 86.77
- f_number: 4.67 to 9.01
- half_field_deg: 30.085 to 13.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for compact cameras. Its last lens carries fine diffractive grooves that
correct the colors, so the lens needs few elements. It has 5 elements. The focal length is 36.2 to
86.77 mm at f/4.67 to f/9.01.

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
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.67 | 30.085 | 3.3 | 10.242 | 11.8 |
| 2 | 61.47 | 6.9 | 19.13 | 9.527 | 4.025 | 31.3 |
| 3 | 86.77 | 9.01 | 13.85 | 12.532 | 1 | 50.27 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.035 | 3.3 | 1.72916 / 54.68 | element 1 |
| 2 | 162.425 | 1 | 1.834 / 37.16 | element 2 |
| 3 | 20.08 | d3 | air |  |
| 4 | infinity | 3.4 | air | stop |
| 5 | -8.114 | 1.2 | 1.80518 / 25.42 | element 3 |
| 6 | -11.389 | 1.1 | air |  |
| 7 | 94.105 | 2.9 | 1.52542 / 55.78 | element 4 |
| 8 | -10.229 | d8 | air | asphere |
| 9 | -13.48376 | 1.9 | 1.52542 / 55.78 | element 5, asphere, diffractive |
| 10 | 232.596 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 1.4511E-04 | -1.6461E-07 | 3.1525E-08 | -4.0898E-10 |
| 9 | 0 | 7.20403E-05 | 6.34744E-07 | -7.9752E-09 | 3.71502E-11 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 9 | 0.0007975452 | -8.409939e-06 | 2.170803e-07 | -2.997422e-09 | 1.315928e-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.12 | printed | EXAMPLE 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.8 | mm | 0.06 | printed | EXAMPLE 1 in text.md |
| f_2 | focal length | position 2 | 61.47 | mm | 0.12 | printed | EXAMPLE 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 31.3 | mm | 0.06 | printed | EXAMPLE 1 in text.md |
| f_3 | focal length | position 3 | 86.77 | mm | 0.12 | printed | EXAMPLE 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 50.27 | mm | 0.06 | printed | EXAMPLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent describes the grooves by the ultra-high index method: a layer without thickness with
  the index 1001 between two nearly equal aspheric surfaces. Here they are an ordinary diffractive
  surface: the shape is that of the side at the lens, and the terms are 1000 times the difference of
  the two sides, developed in powers of r. The radii are printed with 5 decimals, so C2 is uncertain
  by a few percent.
- The table was read by an AI from the text of the patent and traced before it was taken.
