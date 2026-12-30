# Zoom lens, 11 elements, 18.577 to 28.763 mm, f/3.45 to 5.12

- lens: US5007719A/embodiment-5
- source: US5007719A
- example: Embodiment 5 with the lens unit G1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 18.577 to 28.763
- f_number: 3.45 to 5.12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Varifocal imaging optical system having
moire eliminating function". It has 11 elements and 1 aspheric surface. The focal length is 18.577
to 28.763 mm at f/3.45 to 5.12. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the paraxial image of the object, which agrees with the printed distance fB (3.49) to
  0.01.

| position | focal length | object distance | F-number | d7 | d9 | d13 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 18.577 | -500 | 3.45 | 0.566 | 0.5 | 4.374 | 3.496304 |
| 2 | 28.763 | -500 | 5.12 | 0.507 | 4.433 | 0.5 | 3.502952 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | air | stop |
| 2 | infinity | 1 | 1.51633 / 64.15 | element 1 |
| 3 | infinity | 3.5 | air |  |
| 4 | infinity | 1 | 1.51633 / 64.15 | element 2 |
| 5 | infinity | 3.2 | air |  |
| 6 | infinity | 1 | 1.79952 / 42.24 | element 3 |
| 7 | infinity | d7 | air |  |
| 8 | 11.8473 | 3.9754 | 1.51633 / 64.15 | element 4, asphere |
| 9 | 31.4715 | d9 | air |  |
| 10 | infinity | 6.9537 | 1.54869 / 45.55 | element 5 |
| 11 | infinity | 1.2 | air |  |
| 12 | -15.8268 | 0.8 | 1.883 / 40.78 | element 6 |
| 13 | 19.5676 | d13 | air |  |
| 14 | infinity | 2.827 | 1.72916 / 54.68 | element 7 |
| 15 | -14.559 | 0.2 | air |  |
| 16 | 40.627 | 2.5 | 1.72916 / 54.68 | element 8 |
| 17 | -70.113 | 0.2 | air |  |
| 18 | 9.56 | 2.9503 | 1.72916 / 54.68 | element 9 |
| 19 | 38.3084 | 0.97 | 1.84666 / 23.78 | element 10 |
| 20 | 11.3011 | 1.87 | air |  |
| 21 | infinity | 10.5 | 1.54869 / 45.55 | element 11 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | 0 | 1.1857E-05 | 2.5E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.577 | mm | 0.0743 | printed | Embodiment 5 with the lens unit G1 in text.md |
| f_2 | focal length | position 2 | 28.763 | mm | 0.115 | printed | Embodiment 5 with the lens unit G1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the patent prints no distance. With an object 500 behind surface 1 (light which comes in
  slightly convergent, as from the eyepiece of an endoscope) the image falls on the printed distance
  fB, so this was taken, as for the other embodiments.
- The largest image height is 2.2 at the wide end and 3.18 at the long end.
- The patent prints two interchangeable front units. This file has the unit G1 with an aspheric
  surface 8, which makes much spherical aberration against moire; the file embodiment-5-unit-g10 has
  the spherical unit G10.
- The table was read by an AI from the text of the patent and traced before it was taken.
