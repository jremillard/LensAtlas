# Tele converter 1.4x with diffractive surfaces on a zoom lens, 138.8 mm, f/5.6

- lens: US6097547A/example-2
- source: US6097547A
- example: Example 2 with Master lens ML 1 in text.md
- type: converter lens on a zoom lens
- elements: 12
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 138.8
- f_number: 5.6
- half_field_deg: 6.8
- wavelength_um: 0.5876
- reading: AI

## Description

A tele converter of 2 lenses (surfaces 1 to 4) in front of a zoom lens at its longest focal length.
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
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.93794 | 12.5 | 1.52542 / 55.78 | element 1, asphere, diffractive |
| 2 | -167.883 | 11.4 | air |  |
| 3 | -69.6752 | 2.5 | 1.52542 / 55.78 | element 2, asphere, diffractive |
| 4 | 42.414 | 5 | air |  |
| 5 | 57.809 | 2 | 1.84666 / 23.78 | element 3 |
| 6 | 37.754 | 5.9 | 1.72916 / 54.68 | element 4 |
| 7 | 772.201 | 26.349 | air |  |
| 8 | infinity | 1.2 | 1.7725 / 49.6 | element 5 |
| 9 | 20.886 | 6.6 | air |  |
| 10 | -62.168 | 1.2 | 1.7725 / 49.6 | element 6 |
| 11 | 28.92 | 0.2 | air |  |
| 12 | 26.984 | 2.9 | 1.84666 / 23.78 | element 7 |
| 13 | -3780.748 | 2.132 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 35.133 | 2.2 | 1.51633 / 64.14 | element 8, asphere |
| 16 | -148.923 | 0.2 | air |  |
| 17 | 18.464 | 2.4 | 1.48749 / 70.23 | element 9 |
| 18 | 125.952 | 1.6 | air |  |
| 19 | -20.686 | 1.2 | 1.84666 / 23.78 | element 10 |
| 20 | -61.416 | 1 | air |  |
| 21 | 25.457 | 3.1 | 1.65844 / 50.88 | element 11 |
| 22 | -54.972 | 5.4 | air |  |
| 23 | 127.57 | 1.2 | 1.7725 / 49.6 | element 12, asphere |
| 24 | 25.264 | 63.77 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -7.68665E-07 | 1.29766E-10 | -6.75976E-13 | -2.03376E-16 |
| 3 | 0 | 3.21513E-06 | -6.06518E-09 | 2.24105E-11 | -2.14232E-14 |
| 15 | 0 | 2.9181E-05 | 1.3889E-07 | 3.1922E-10 | 1.5436E-12 |
| 23 | 0 | -7.7482E-05 | -3.2732E-07 | 2.5377E-09 | -2.143E-11 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | -0.000234569 | -4.29368E-07 | -2.89218E-11 | -3.71651E-13 | 2.36178E-16 |
| 3 | 0.000188485 | 1.34912E-06 | -1.445E-09 | 7.2009E-12 | -8.29983E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 138.8 | mm | 0.139 | printed | Example 2 with Master lens ML 1 in text.md |
| bf | paraxial focus from the last surface |  | 63.77 | mm | 0.03 | printed | Example 2 with Master lens ML 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints each diffractive surface as a layer of no thickness with the index 1001 between
  two almost equal faces. Here it is one surface, the face of the lens itself, with the phase
  calculated from the difference of the two faces: C = 1000 times the difference of their heights.
- Traced with the diffractive surfaces, the focal length and the printed back focal distance follow
  within 0.01 %.
- The zoom lens is master-lens-1 of this patent; its surfaces follow after number 4.
- The index of the first layer is printed as 1.1001 and read as 1001.
- The table was read by an AI from the text of the patent and traced before it was taken.
