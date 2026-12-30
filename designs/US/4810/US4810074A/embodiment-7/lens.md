# Photographic lens, 4 elements, 100 mm, f/2.88

- lens: US4810074A/embodiment-7
- source: US4810074A
- example: Embodiment 7 in text.md
- type: photographic lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.88
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: AI

## Description

A photographic lens by Minolta Camera Kabushiki Kaisha from the patent "Photographic lens system".
It has 4 elements and 1 aspheric surface. The focal length is 100 mm at f/2.88, with a half field of
31.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 3.71 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.768 | 12.14 | 1.72 / 50.31 | element 1 |
| 2 | 65.72 | 4.29 | air |  |
| 3 | -110.908 | 3.43 | 1.70055 / 30.11 | element 2 |
| 4 | 28.798 | 2.43 | air |  |
| 5 | 52.331 | 10.29 | 1.781 / 44.55 | element 3 |
| 6 | -52.331 | 0.57 | air |  |
| 7 | -71.47 | 3.71 | 1.4914 / 57.82 | element 4 |
| 8 | -186.805 | 75.22680 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -7.7348E-07 | -8.9582E-10 | -2.386E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 8: the text prints "B = C = -0.89582 x -0.77348 x 10^-9 10^-6", with the numbers and the
  powers of ten out of order. A4 = -0.77348 x 10^-6 and A6 = -0.89582 x 10^-9 are right: only this
  order gives the depths of the asphere that the patent prints for 4, 8 and 13.4 mm (-0.0002,
  -0.0038, -0.0549).
- Misprint corrected: the thickness of the last lens is 3.71, the patent text has 0.71. With it the
  printed focal length follows (99.997, before 99.57), and so does the printed ratio d6 / (D + t) =
  0.014.
- The table was read by an AI from the text of the patent and traced before it was taken.
