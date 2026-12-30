# Zoom lens for digital cameras, 10 elements, 7.42 to 34.91 mm, f/2.88 to 4.5

- lens: US6577450B2/example-1
- source: US6577450B2
- example: Numerical example 1, in text.md
- type: zoom lens for digital cameras
- elements: 10
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.42 to 34.91
- f_number: 2.88 to 4.5
- half_field_deg: 31.2 to 7.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for digital cameras by Canon Kabushiki Kaisha from the patent "Zoom lens and optical
apparatus using the same". It has 10 elements and 3 aspheric surfaces. The focal length is 7.42 to
34.91 mm at f/2.88 to 4.5, with a half field of 31.2 to 7.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the design wavelength
  of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d12 | d15 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.42 | 2.88 | 31.2 | 1 | 30.5 | 3.78 | 3 | 3.296301 |
| 2 | 14.19 | not given | not given | 10.17 | 14.57 | 5.46 | 5.07 | 3.297943 |
| 3 | 34.91 | 4.5 | 7.3 | 23.4 | 3.36 | 17.02 | 6.02 | 3.305148 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.949 | 3.4 | 1.51633 / 64.1 | element 1 |
| 2 | 502.326 | d2 | air |  |
| 3 | -294.249 | 1.6 | 1.83481 / 42.7 | element 2 |
| 4 | 7.938 | 3.5 | air | diffractive, asphere |
| 5 | 14.94 | 2.8 | 1.84666 / 23.9 | element 3 |
| 6 | 36.073 | d6 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 9.254 | 2.8 | 1.7433 / 49.3 | element 4, asphere |
| 9 | -410.537 | 0.3 | air |  |
| 10 | 10.725 | 2.4 | 1.6968 / 55.5 | element 5 |
| 11 | 53.748 | 0.7 | 1.84666 / 23.9 | element 6 |
| 12 | 5.703 | d12 | air |  |
| 13 | 21.783 | 2.8 | 1.73077 / 40.5 | element 7, asphere |
| 14 | -10.686 | 0.8 | 1.6935 / 53.2 | element 8 |
| 15 | -82.896 | d15 | air |  |
| 16 | infinity | 1.2 | 1.5188 / 64.2 | element 9 |
| 17 | infinity | 1.56 | 1.55232 / 63.4 | element 10 |
| 18 | infinity | 0.74 | air |  |
| 19 | infinity | 0.5 | 1.55671 / 58.6 | glass block |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -0.876454 | 4.44576E-05 | 3.58964E-07 | -3.1535E-09 |
| 8 | -1.56955 | 1.31473E-04 | -4.43182E-07 | 7.17181E-09 |
| 13 | -10.2716 | 1.00018E-04 | -1.03504E-06 | 7.38711E-09 |

| surface | C2 | C4 |
|---|---|---|
| 4 | -7.1207E-05 | 7.7896E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.42 | mm | 0.0334 | printed | Numerical example 1, in text.md |
| f_2 | focal length | position 2 | 14.19 | mm | 0.0334 | printed | Numerical example 1, in text.md |
| f_3 | focal length | position 3 | 34.91 | mm | 0.0334 | printed | Numerical example 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
