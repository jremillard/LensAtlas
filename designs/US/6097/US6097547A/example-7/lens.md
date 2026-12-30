# Wide converter 0.8x with diffractive surfaces on a zoom lens, 23.19 mm, f/4.6

- lens: US6097547A/example-7
- source: US6097547A
- example: Example 7 with Master lens ML 2 in text.md
- type: converter lens on a zoom lens
- elements: 14
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.19
- f_number: 4.6
- half_field_deg: 44.535
- wavelength_um: 0.5876
- reading: AI

## Description

A wide converter of 3 lenses (surfaces 1 to 6) in front of a zoom lens at its shortest focal length.
It changes the focal length from 29 to 23.19 mm. Two of its faces carry fine diffractive rings that
take away the color error, so plastic lenses are enough. By Olympus Optical Co., Ltd..

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the d line (587.6 nm), first order, so in radians 2π φ / 0.0005876. At another wavelength λ the
  path is φ λ / 587.6 nm. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.535 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.683 | 2.8 | 1.51633 / 64.14 | element 1 |
| 2 | 34.665 | 15 | air |  |
| 3 | 114.86714 | 2.8 | 1.52542 / 55.78 | element 2, diffractive |
| 4 | 37.366 | 10 | air | asphere |
| 5 | 43.36879 | 13 | 1.52542 / 55.78 | element 3, diffractive |
| 6 | -675.718 | 2 | air | asphere |
| 7 | 134.742 | 2.2 | 1.7432 / 49.34 | element 4 |
| 8 | 27.082 | 7 | air |  |
| 9 | -435.775 | 1.9 | 1.757 / 47.82 | element 5 |
| 10 | 48.328 | 0.15 | air |  |
| 11 | 36.75 | 4.5 | 1.84666 / 23.78 | element 6 |
| 12 | 131.817 | 12.5 | air |  |
| 13 | 62.216 | 2 | 1.48749 / 70.23 | element 7 |
| 14 | 44.146 | 36.894 | air |  |
| 15 | 45.529 | 1.5 | 1.84666 / 23.78 | element 8 |
| 16 | 21.55 | 6.5 | 1.713 / 53.87 | element 9 |
| 17 | -97.309 | 0.15 | air |  |
| 18 | 25.213 | 4.85 | 1.48749 / 70.23 | element 10 |
| 19 | infinity | 2.8 | air |  |
| 20 | infinity | 1 | air | stop |
| 21 | -95.677 | 3.5 | 1.80518 / 25.42 | element 11 |
| 22 | -17.366 | 1.4 | 1.762 / 40.1 | element 12 |
| 23 | 39.848 | 16.887 | air |  |
| 24 | 88.516 | 4 | 1.53996 / 59.45 | element 13 |
| 25 | -39.402 | 0.15 | air | asphere |
| 26 | -97.542 | 1.6 | 1.80518 / 25.42 | element 14 |
| 27 | 215.6 | 38.84 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | -1.64493E-06 | -1.08718E-10 | 0 | 0 | 0 |
| 6 | 0 | -1.78937E-06 | -1.57904E-09 | 0 | 0 | 0 |
| 25 | 0 | 1.867E-05 | 9.9813E-09 | 5.8878E-10 | -3.5096E-12 | 1.5481E-16 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 3 | 0.000551298 | -1.57416E-07 | 2.02309E-10 | 1.312E-16 | 8.94809E-21 |
| 5 | -0.000428013 | 1.31795E-07 | -7.99682E-10 | -3.51828E-14 | -1.68358E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.19 | mm | 0.023 | printed | Example 7 with Master lens ML 2 in text.md |
| bf | paraxial focus from the last surface |  | 38.84 | mm | 0.03 | printed | Example 7 with Master lens ML 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints each diffractive surface as a layer of no thickness with the index 1001 between
  two almost equal faces. Here it is one surface, the face of the lens itself, with the phase
  calculated from the difference of the two faces: C = 1000 times the difference of their heights.
- Traced with the diffractive surfaces, the focal length and the printed back focal distance follow
  within 0.01 %.
- The zoom lens (Master lens ML 2) is [US5504626A, embodiment 2](../../../../US/5504/US5504626A/embodiment-2/lens.md) alone; its surfaces follow after number 6.
- Radius 11 of the zoom lens is printed as 97.30900 and taken as -97.309, as US5504626A prints it.
- The table was read by an AI from the text of the patent and traced before it was taken.
