# Zoom lens for compact cameras, 4 elements, 39.1 to 112.5 mm, f/3.64 to 10.48

- lens: US6236515B1/embodiment-10
- source: US6236515B1
- example: Embodiment 10, in text.md
- type: zoom lens for compact cameras
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 112.5
- f_number: 3.64 to 10.48
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Minolta Co., Ltd. from the patent "Zoom lens system". It has 4
elements and 4 aspheric surfaces. The focal length is 39.1 to 112.5 mm at f/3.64 to 10.48. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 + C8 r^8 + C10 r^10 +
  C12 r^12 in mm at the design wavelength of 587.6 nm, first order. At another wavelength λ the path
  is φ λ / 587.6. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d9 |
|---|---|---|---|---|
| 1 | 39.1 | 3.64 | 14.192 | 9.757174 |
| 2 | 75 | 6.98 | 5.471 | 42.42093 |
| 3 | 112.5 | 10.48 | 2.305 | 76.54984 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.74 | 2.5 | 1.5834 / 30.23 | element 1, asphere |
| 2 | 15.915 | 3.497 | air | asphere |
| 3 | 76.274 | 4 | 1.5251 / 56.38 | element 2 |
| 4 | -12.535 | 1.7 | air | diffractive |
| 5 | infinity | d5 | air | stop |
| 6 | -60.954 | 3.2 | 1.5834 / 30.23 | element 3, diffractive, asphere |
| 7 | -28.401 | 4.29 | air | asphere |
| 8 | -10.833 | 1 | 1.7859 / 43.93 | element 4 |
| 9 | -36.491 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.55029E-04 | -7.31556E-07 | -9.04215E-09 | 2.82648E-11 | 5.26596E-12 | 0 |
| 2 | 0 | -2.87678E-04 | -6.53773E-07 | 3.04236E-08 | -9.95792E-11 | 3.35588E-12 | 0 |
| 6 | 0 | 6.42592E-05 | 5.12484E-07 | -1.38462E-08 | 1.70728E-10 | 0 | 0 |
| 7 | 0 | 9.87099E-06 | 7.51184E-07 | -4.4517E-08 | 1.07241E-09 | -1.29625E-11 | 6.45127E-14 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 |
|---|---|---|---|---|---|---|
| 4 | -0.000725685 | 6.5006E-06 | -6.83676E-08 | 9.82012E-10 | 3.02538E-11 | -1.1081E-12 |
| 6 | 0.000741273 | -1.80446E-05 | 6.61725E-07 | -1.8975E-08 | 2.40798E-10 | -1.08042E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | Embodiment 10, in text.md |
| f_2 | focal length | position 2 | 75 | mm | 0.3 | printed | Embodiment 10, in text.md |
| f_3 | focal length | position 3 | 112.5 | mm | 0.45 | printed | Embodiment 10, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A10 of surface 2 is printed here without a minus sign. The sister patent US6067196A prints
  -9.95792E-11, which is a little sharper; it is used here. The outermost light rays still miss the
  focus noticeably.
- Diffractive surface: the patent prints the phase as (2π/λ)(R2 h² + R4 h⁴ + ...), λ = 585.75 nm.
  The printed focal lengths follow with these numbers, so they are optical path in mm.
- The patent does not print the image distance or the field.
- **Doubtful values:** the outermost rays of the last position miss by a lot. A10 of surface 1
  (printed 0.282648E-10) or of surface 2 (0.995792E-10) may have a wrong exponent or sign; the text
  does not decide it, the numbers are as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
