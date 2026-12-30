# Zoom lens, 6 elements, 36.21 to 135.24 mm, f/4.67 to 14.18

- lens: US5982544A/example-4
- source: US5982544A
- example: EXAMPLE 4 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.21 to 135.24
- f_number: 4.67 to 14.18
- half_field_deg: 30.15 to 9.065
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for compact cameras. Its last two groups carry fine diffractive grooves that
correct the colors, so the lens needs few elements. It has 6 elements. The focal length is 36.21 to
135.24 mm at f/4.67 to f/14.18.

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
| 1 | 36.21 | 4.67 | 30.15 | 3.3 | 10.546 | 11.8 |
| 2 | 85.74 | 9.5 | 14.115 | 10.583 | 3.273 | 48.49 |
| 3 | 135.24 | 14.18 | 9.065 | 12.836 | 1 | 84.61 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.793 | 3 | 1.72916 / 54.68 | element 1, asphere |
| 2 | 57.683 | 1 | 1.834 / 37.16 | element 2 |
| 3 | 16.559 | d3 | air |  |
| 4 | infinity | 2 | air | stop |
| 5 | -10.725 | 0.8 | 1.83481 / 42.72 | element 3 |
| 6 | -61.352 | 0.1 | air |  |
| 7 | 32.684 | 3.8 | 1.57501 / 41.5 | element 4 |
| 8 | -17.634 | 0.7 | air |  |
| 9 | 91.25489 | 2 | 1.52542 / 55.78 | element 5, diffractive |
| 10 | -14.199 | d10 | air | asphere |
| 11 | -13.0012 | 1.9 | 1.52542 / 55.78 | element 6, asphere, diffractive |
| 12 | 86.368 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.1519E-06 | 4.5191E-09 | -7.2403E-11 | 3.7235E-12 |
| 10 | 0 | 1.4821E-04 | -1.2268E-07 | 1.9537E-08 | -2.032E-10 |
| 11 | 0 | 8.01925E-05 | 8.49961E-07 | -1.09391E-08 | 5.02986E-11 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 9 | -0.001396941 | -1.258455e-07 | -1.259665e-11 | -1.323919e-15 | -1.431207e-19 |
| 11 | 0.001626987 | -8.280669e-06 | 2.595932e-07 | -3.315742e-09 | 1.458112e-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.21 | mm | 0.12 | printed | EXAMPLE 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.8 | mm | 0.06 | printed | EXAMPLE 4 in text.md |
| f_2 | focal length | position 2 | 85.74 | mm | 0.12 | printed | EXAMPLE 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 48.49 | mm | 0.06 | printed | EXAMPLE 4 in text.md |
| f_3 | focal length | position 3 | 135.24 | mm | 0.12 | printed | EXAMPLE 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 84.61 | mm | 0.06 | printed | EXAMPLE 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints r12 = -13.0065. The next surface, -13.00120, is the other side of the same
  layer; the printed power of the grooves (-0.0033) and all focal lengths need r12 = -13.00065. A
  zero was lost.
- The patent prints A10 of surface 12 as 4.02850 x 10^-11. The other side of the layer has 5.02986;
  with 5.02850 the long end is sharp, with 4.02850 it is not. Read as 5.02850.
- The patent describes the grooves by the ultra-high index method: a layer without thickness with
  the index 1001 between two nearly equal aspheric surfaces. Here they are an ordinary diffractive
  surface: the shape is that of the side at the lens, and the terms are 1000 times the difference of
  the two sides, developed in powers of r. The radii are printed with 5 decimals, so C2 is uncertain
  by a few percent.
- The table was read by an AI from the text of the patent and traced before it was taken.
