# Tele converter 1.4x with diffractive surfaces on a zoom lens, 138.8 mm, f/5.6

- lens: US6097547A/example-4
- source: US6097547A
- example: Example 4 with Master lens ML 1 in text.md
- type: converter lens on a zoom lens
- elements: 13
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 138.8
- f_number: 5.6
- half_field_deg: 6.82
- wavelength_um: 0.5876
- reading: AI

## Description

A tele converter of 3 lenses (surfaces 1 to 6) in front of a zoom lens at its longest focal length.
It changes the focal length from 99.9 to 138.8 mm. Two of its faces carry fine diffractive rings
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
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.82 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.214 | 3 | 1.60342 / 38.03 | element 1 |
| 2 | 35.051 | 1 | air |  |
| 3 | 37.116 | 14 | 1.49241 / 57.66 | element 2 |
| 4 | infinity | 15.5 | air | diffractive |
| 5 | -992.579 | 2.5 | 1.49241 / 57.66 | element 3, diffractive |
| 6 | 40.176 | 5 | air | asphere |
| 7 | 57.809 | 2 | 1.84666 / 23.78 | element 4 |
| 8 | 37.754 | 5.9 | 1.72916 / 54.68 | element 5 |
| 9 | 772.201 | 26.349 | air |  |
| 10 | infinity | 1.2 | 1.7725 / 49.6 | element 6 |
| 11 | 20.886 | 6.6 | air |  |
| 12 | -62.168 | 1.2 | 1.7725 / 49.6 | element 7 |
| 13 | 28.92 | 0.2 | air |  |
| 14 | 26.984 | 2.9 | 1.84666 / 23.78 | element 8 |
| 15 | -3780.748 | 2.132 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 35.133 | 2.2 | 1.51633 / 64.14 | element 9, asphere |
| 18 | -148.923 | 0.2 | air |  |
| 19 | 18.464 | 2.4 | 1.48749 / 70.23 | element 10 |
| 20 | 125.952 | 1.6 | air |  |
| 21 | -20.686 | 1.2 | 1.84666 / 23.78 | element 11 |
| 22 | -61.416 | 1 | air |  |
| 23 | 25.457 | 3.1 | 1.65844 / 50.88 | element 12 |
| 24 | -54.972 | 5.4 | air |  |
| 25 | 127.57 | 1.2 | 1.7725 / 49.6 | element 13, asphere |
| 26 | 25.264 | 63.73 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -3.20639E-06 | 2.18276E-08 | -6.3904E-11 | 4.16156E-14 |
| 17 | 0 | 2.9181E-05 | 1.3889E-07 | 3.1922E-10 | 1.5436E-12 |
| 25 | 0 | -7.7482E-05 | -3.2732E-07 | 2.5377E-09 | -2.143E-11 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 4 | -0.000526026 | -5.72378E-08 | 4.40443E-10 | -8.92423E-13 | 4.6225E-16 |
| 5 | 0.000686079 | 1.42737E-06 | -1.02511E-08 | 3.00125E-11 | -2.74082E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 138.8 | mm | 0.139 | printed | Example 4 with Master lens ML 1 in text.md |
| bf | paraxial focus from the last surface |  | 63.73 | mm | 0.03 | printed | Example 4 with Master lens ML 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints each diffractive surface as a layer of no thickness with the index 1001 between
  two almost equal faces. Here it is one surface, the face of the lens itself, with the phase
  calculated from the difference of the two faces: C = 1000 times the difference of their heights.
- Traced with the diffractive surfaces, the focal length and the printed back focal distance follow
  within 0.01 %.
- The zoom lens is master-lens-1 of this patent; its surfaces follow after number 6.
- The table was read by an AI from the text of the patent and traced before it was taken.
