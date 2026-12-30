# Viewfinder eyepiece, 3 elements, 26.27 mm

- lens: US8345139B2/example-1
- source: US8345139B2
- example: Numerical Example 1, in text.md
- type: viewfinder eyepiece
- elements: 3
- surfaces: sphere, conic
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 26.27
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by Canon Kabushiki Kaisha from the patent "Eyepiece lens for viewfinder". It
has 3 elements and one conic surface. The focal length is 26.27 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 8.
- Aperture: not given. No expected value depends on it. Use a pupil of 6 mm at the eye for drawings.
- Field: object heights up to 6.6.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | focal length | d1 | d7 |
|---|---|---|---|
| 1 | 26.27 | 12.61 | 24.84 |
| 2 | 26.27 | 16.58 | 20.87 |
| 3 | 26.27 | 17.96 | 19.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | display |
| 2 | 17.728 | 4.9 | 1.49171 / 57.4 | element 1, asphere |
| 3 | 3586.809 | 6 | air |  |
| 4 | 146.194 | 1.3 | 1.80518 / 25.4 | element 2 |
| 5 | 30.001 | 2 | air |  |
| 6 | 60.678 | 5.35 | 1.6968 / 55.5 | element 3 |
| 7 | -24.84 | d7 | air |  |
| 8 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -3.56359 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26.27 | mm | 0.02 | printed | table of Numerical Example 1 in text.md |
| f_2 | focal length | position 2 | 26.27 | mm | 0.02 | printed | table of Numerical Example 1 in text.md |
| f_3 | focal length | position 3 | 26.27 | mm | 0.02 | printed | table of Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the pupil of the eye, the display (surface 1) appears at -5.50, -0.01 and 2.00 dioptres
  in the three positions. The patent prints -5.5, 0 and 2.
- The field is half the diagonal of the display, from the ratio 0.50 of diagonal and focal length in
  Table 1 of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
