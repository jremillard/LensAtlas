# Zoom lens, 6 elements, 36.23 to 101.66 mm, f/4.67 to 10.75

- lens: US5982544A/example-2
- source: US5982544A
- example: EXAMPLE 2 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.23 to 101.66
- f_number: 4.67 to 10.75
- half_field_deg: 30.065 to 11.965
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for compact cameras. Its last lens carries fine diffractive grooves that
correct the colors, so the lens needs few elements. It has 6 elements. The focal length is 36.23 to
101.66 mm at f/4.67 to f/10.75.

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
| 1 | 36.23 | 4.67 | 30.065 | 3.3 | 9.593 | 11.81 |
| 2 | 68.93 | 7.76 | 17.335 | 9.39 | 3.513 | 35.82 |
| 3 | 101.66 | 10.75 | 11.965 | 11.883 | 1 | 59.39 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.914 | 3 | 1.72916 / 54.68 | element 1 |
| 2 | 80.874 | 0.8 | 1.834 / 37.16 | element 2 |
| 3 | 17.637 | d3 | air | asphere |
| 4 | infinity | 2.7 | air | stop |
| 5 | -10.842 | 0.8 | 1.834 / 37.16 | element 3 |
| 6 | -23.184 | 1 | air |  |
| 7 | 40.993 | 3.5 | 1.56384 / 60.67 | element 4 |
| 8 | -19.335 | 0.1 | air |  |
| 9 | -159.941 | 2.2 | 1.52542 / 55.78 | element 5 |
| 10 | -15.09 | d10 | air | asphere |
| 11 | -12.82117 | 1.9 | 1.52542 / 55.78 | element 6, asphere, diffractive |
| 12 | 87.39 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.236E-06 | 5.5125E-08 | -1.55E-09 | 0 |
| 10 | 0 | 1.2409E-04 | 1.2433E-07 | 5.5134E-11 | -2.6274E-11 |
| 11 | 0 | 8.00637E-05 | 8.49194E-07 | -1.09494E-08 | 5.0286E-11 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 11 | 0.0009429461 | -1.399767e-05 | 3.018111e-07 | -3.483898e-09 | 1.463568e-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.23 | mm | 0.12 | printed | EXAMPLE 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.81 | mm | 0.06 | printed | EXAMPLE 2 in text.md |
| f_2 | focal length | position 2 | 68.93 | mm | 0.12 | printed | EXAMPLE 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 35.82 | mm | 0.06 | printed | EXAMPLE 2 in text.md |
| f_3 | focal length | position 3 | 101.66 | mm | 0.12 | printed | EXAMPLE 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 59.39 | mm | 0.06 | printed | EXAMPLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints d1 = 3.300. With 3.000 all three focal lengths and image distances follow to 5
  digits, and so does the printed length of the lens (28.89). Read as 3.000.
- The patent describes the grooves by the ultra-high index method: a layer without thickness with
  the index 1001 between two nearly equal aspheric surfaces. Here they are an ordinary diffractive
  surface: the shape is that of the side at the lens, and the terms are 1000 times the difference of
  the two sides, developed in powers of r. The radii are printed with 5 decimals, so C2 is uncertain
  by a few percent.
- The table was read by an AI from the text of the patent and traced before it was taken.
