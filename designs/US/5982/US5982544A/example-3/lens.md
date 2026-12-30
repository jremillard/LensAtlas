# Zoom lens, 6 elements, 36.2 to 115.85 mm, f/4.67 to 12.26

- lens: US5982544A/example-3
- source: US5982544A
- example: EXAMPLE 3 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 115.85
- f_number: 4.67 to 12.26
- half_field_deg: 30.075 to 10.54
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for compact cameras. Its last lens carries fine diffractive grooves that
correct the colors, so the lens needs few elements. It has 6 elements. The focal length is 36.2 to
115.85 mm at f/4.67 to f/12.26.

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

| position | focal length | F-number | half field (deg) | d3 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.67 | 30.075 | 3.3 | 8.423 | 11.8 |
| 2 | 76.01 | 8.52 | 15.805 | 8.758 | 2.974 | 38.8 |
| 3 | 115.85 | 12.26 | 10.54 | 10.713 | 1 | 65.41 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.948 | 3 | 1.72916 / 54.68 | element 1, asphere |
| 2 | 64.537 | 1 | 1.834 / 37.16 | element 2 |
| 3 | 16.106 | d3 | air |  |
| 4 | infinity | 1.3 | air | stop |
| 5 | -12.473 | 1 | 1.834 / 37.16 | element 3 |
| 6 | -44.327 | 0.1 | air |  |
| 7 | 28.534 | 5.2 | 1.56883 / 56.36 | element 4 |
| 8 | -26.14 | 0.1 | air |  |
| 9 | 47.274 | 2.7 | 1.52542 / 55.78 | element 5 |
| 10 | -16.075 | d10 | air | asphere |
| 11 | -12.367 | 1.9 | 1.6968 / 55.53 | element 6, asphere |
| 12 | infinity | d12 | air | to the image, diffractive |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.1493E-06 | -7.1009E-08 | 1.2395E-09 | 0 |
| 10 | 0 | 1.6448E-04 | -9.6008E-07 | 3.5176E-08 | -4.4155E-10 |
| 11 | 0 | 1.0417E-04 | -1.764E-07 | 4.9475E-09 | -2.9168E-11 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 12 | 0.00100486 | -7.97466e-06 | 3.97516e-08 | 8.11477e-11 | -1.07797e-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.12 | printed | EXAMPLE 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.8 | mm | 0.06 | printed | EXAMPLE 3 in text.md |
| f_2 | focal length | position 2 | 76.01 | mm | 0.12 | printed | EXAMPLE 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 38.8 | mm | 0.06 | printed | EXAMPLE 3 in text.md |
| f_3 | focal length | position 3 | 115.85 | mm | 0.12 | printed | EXAMPLE 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 65.41 | mm | 0.06 | printed | EXAMPLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent describes the grooves by the ultra-high index method: a layer without thickness with
  the index 1001 between two nearly equal aspheric surfaces. Here they are an ordinary diffractive
  surface: the shape is that of the side at the lens, and the terms are 1000 times the difference of
  the two sides, developed in powers of r. The radii are printed with 5 decimals, so C2 is uncertain
  by a few percent.
- The table was read by an AI from the text of the patent and traced before it was taken.
