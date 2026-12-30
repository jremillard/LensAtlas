# Wide converter 0.8x with diffractive surfaces on a zoom lens, 20.08 mm, f/5.6

- lens: US6097547A/example-5
- source: US6097547A
- example: Example 5 with Master lens ML 1 in text.md
- type: converter lens on a zoom lens
- elements: 12
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.08
- f_number: 5.6
- half_field_deg: 42.365
- wavelength_um: 0.5876
- reading: AI

## Description

A wide converter of 2 lenses (surfaces 1 to 4) in front of a zoom lens at its shortest focal length.
It changes the focal length from 25.1 to 20.08 mm. Two of its faces carry fine diffractive rings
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
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.365 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.63096 | 2.8 | 1.52542 / 55.78 | element 1, diffractive |
| 2 | 38.136 | 21 | air |  |
| 3 | 101.19986 | 8.1 | 1.52542 / 55.78 | element 2, diffractive |
| 4 | -203.544 | 5 | air |  |
| 5 | 57.809 | 2 | 1.84666 / 23.78 | element 3 |
| 6 | 37.754 | 5.9 | 1.72916 / 54.68 | element 4 |
| 7 | 772.201 | 1 | air |  |
| 8 | infinity | 1.2 | 1.7725 / 49.6 | element 5 |
| 9 | 20.886 | 6.6 | air |  |
| 10 | -62.168 | 1.2 | 1.7725 / 49.6 | element 6 |
| 11 | 28.92 | 0.2 | air |  |
| 12 | 26.984 | 2.9 | 1.84666 / 23.78 | element 7 |
| 13 | -3780.748 | 27.595 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 35.133 | 2.2 | 1.51633 / 64.14 | element 8, asphere |
| 16 | -148.923 | 0.2 | air |  |
| 17 | 18.464 | 2.4 | 1.48749 / 70.23 | element 9 |
| 18 | 125.952 | 1.6 | air |  |
| 19 | -20.686 | 1.2 | 1.84666 / 23.78 | element 10 |
| 20 | -61.416 | 5.469 | air |  |
| 21 | 25.457 | 3.1 | 1.65844 / 50.88 | element 11 |
| 22 | -54.972 | 5.4 | air |  |
| 23 | 127.57 | 1.2 | 1.7725 / 49.6 | element 12, asphere |
| 24 | 25.264 | 33.68 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | 2.9181E-05 | 1.3889E-07 | 3.1922E-10 | 1.5436E-12 |
| 23 | 0 | -7.7482E-05 | -3.2732E-07 | 2.5377E-09 | -2.143E-11 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | 0.000734572 | -2.63999E-07 | 2.18549E-10 | 7.05057E-17 | 3.55277E-21 |
| 3 | -0.000644038 | 3.14151E-07 | -9.16644E-10 | -3.28012E-16 | -2.8829E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.08 | mm | 0.02 | printed | Example 5 with Master lens ML 1 in text.md |
| bf | paraxial focus from the last surface |  | 33.68 | mm | 0.03 | printed | Example 5 with Master lens ML 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints each diffractive surface as a layer of no thickness with the index 1001 between
  two almost equal faces. Here it is one surface, the face of the lens itself, with the phase
  calculated from the difference of the two faces: C = 1000 times the difference of their heights.
- Traced with the diffractive surfaces, the focal length and the printed back focal distance follow
  within 0.01 %.
- The zoom lens is master-lens-1 of this patent; its surfaces follow after number 4.
- One Abbe number of the diffractive layers is printed as 3.45 in place of -3.45, the value of every
  diffractive surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
