# Tele converter 1.4x with diffractive surfaces on a zoom lens, 148.91 mm, f/5.9

- lens: US6097547A/example-6
- source: US6097547A
- example: Example 6 with Master lens ML 2 in text.md
- type: converter lens on a zoom lens
- elements: 13
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 148.91
- f_number: 5.9
- half_field_deg: 7.98
- wavelength_um: 0.5876
- reading: AI

## Description

A tele converter of 2 lenses (surfaces 1 to 4) in front of a zoom lens at its longest focal length.
It changes the focal length from 106.11 to 148.91 mm. Two of its faces carry fine diffractive rings
that take away the color error, so plastic lenses are enough. By Olympus Optical Co., Ltd..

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
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.98 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.9416 | 12 | 1.51633 / 64.14 | element 1, diffractive |
| 2 | -160.511 | 13.2 | air |  |
| 3 | -69.60258 | 2.5 | 1.51633 / 64.14 | element 2, diffractive |
| 4 | 46.977 | 5 | air |  |
| 5 | 134.742 | 2.2 | 1.7432 / 49.34 | element 3 |
| 6 | 27.082 | 7 | air |  |
| 7 | -435.775 | 1.9 | 1.757 / 47.82 | element 4 |
| 8 | 48.328 | 0.15 | air |  |
| 9 | 36.75 | 4.5 | 1.84666 / 23.78 | element 5 |
| 10 | 131.817 | 1.3 | air |  |
| 11 | 62.216 | 2 | 1.48749 / 70.23 | element 6 |
| 12 | 44.146 | 1.465 | air |  |
| 13 | 45.529 | 1.5 | 1.84666 / 23.78 | element 7 |
| 14 | 21.55 | 6.5 | 1.713 / 53.87 | element 8 |
| 15 | -97.309 | 0.15 | air |  |
| 16 | 25.213 | 4.85 | 1.48749 / 70.23 | element 9 |
| 17 | infinity | 12.241 | air |  |
| 18 | infinity | 1 | air | stop |
| 19 | -95.677 | 3.5 | 1.80518 / 25.42 | element 10 |
| 20 | -17.366 | 1.4 | 1.762 / 40.1 | element 11 |
| 21 | 39.848 | 1.8 | air |  |
| 22 | 88.516 | 4 | 1.53996 / 59.45 | element 12 |
| 23 | -39.402 | 0.15 | air | asphere |
| 24 | -97.542 | 1.6 | 1.80518 / 25.42 | element 13 |
| 25 | 215.6 | 89.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 23 | 0 | 1.867E-05 | 9.9813E-09 | 5.8878E-10 | -3.5096E-12 | 1.5481E-16 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | -0.000412981 | -2.25549E-07 | 3.82965E-11 | 7.44181E-14 | -5.25331E-18 |
| 3 | 0.000607955 | 1.75877E-07 | 1.62829E-09 | -1.00167E-11 | 5.43433E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 148.91 | mm | 0.149 | printed | Example 6 with Master lens ML 2 in text.md |
| bf | paraxial focus from the last surface |  | 89.48 | mm | 0.03 | printed | Example 6 with Master lens ML 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints each diffractive surface as a layer of no thickness with the index 1001 between
  two almost equal faces. Here it is one surface, the face of the lens itself, with the phase
  calculated from the difference of the two faces: C = 1000 times the difference of their heights.
- Traced with the diffractive surfaces, the focal length and the printed back focal distance follow
  within 0.01 %.
- The zoom lens (Master lens ML 2) is [US5504626A, embodiment 2](../../../../US/5504/US5504626A/embodiment-2/lens.md) alone; its surfaces follow after number 4.
- Radius 11 of the zoom lens is printed as 97.30900 and taken as -97.309, as US5504626A prints it.
- The table was read by an AI from the text of the patent and traced before it was taken.
