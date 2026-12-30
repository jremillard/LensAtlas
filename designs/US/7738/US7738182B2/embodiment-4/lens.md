# Wide-angle zoom lens, 11 elements, 24.33 to 47 mm, f/3.4 to f/4.7, diffractive

- lens: US7738182B2/embodiment-4
- source: US7738182B2
- example: Fourth Numerical Embodiment, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.33 to 47
- f_number: 3.4 to 4.7
- half_field_deg: 41.65 to 24.7
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens for cameras by Canon from the patent "Image pickup optical system and image
pickup apparatus including the same". It has 11 elements. A diffractive face corrects the color
errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d18 | d21 |
|---|---|---|---|---|---|---|
| 1 | 24.33 | 3.4 | 41.65 | 22.78 | -0.5 | 36.469 |
| 2 | 36.5 | 4 | 30.65 | 7.72 | 11.65 | 36.475 |
| 3 | 47 | 4.7 | 24.7 | 0.99 | 22.15 | 36.47 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.684 | 1.71 | 1.69680 / 55.53 | element 1 |
| 2 | 14.818 | 7.75 | air | asphere |
| 3 | -129.321 | 1.44 | 1.49700 / 81.54 | element 2 |
| 4 | 247.169 | 4.31 | air |  |
| 5 | 28.943 | 2 | 1.80518 / 25.42 | element 3 |
| 6 | 42.588 | d6 | air |  |
| 7 | 30.646 | 2.4 | 1.61800 / 63.33 | element 4 |
| 8 | 162.705 | 2 | air |  |
| 9 | infinity | 3 | air | stop |
| 10 | 25.311 | 7 | 1.72000 / 43.69 | element 5 |
| 11 | -16 | 1.1 | 1.80440 / 39.59 | element 6 |
| 12 | 34.294 | 0.34 | air |  |
| 13 | 21.159 | 2 | 1.69680 / 55.53 | element 7 |
| 14 | 82.977 | 1.43 | 1.80518 / 25.42 | element 8 |
| 15 | 19.491 | 2.33 | air | asphere |
| 16 | -43.012 | 1.5 | 1.74950 / 35.30 | element 9 |
| 17 | -27.445 | 1 | 1.74950 / 35.30 | diffractive, element 10 |
| 18 | -21.18 | d18 | air |  |
| 19 | infinity | 2.2 | air | flare stop |
| 20 | 45.048 | 1.55 | 1.67790 / 55.34 | element 11 |
| 21 | 48.745 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.600516 | 8.641561E-06 | 2.010743E-08 | 1.155441E-10 |
| 15 | 0.1871816 | 1.940241E-05 | -5.43097E-08 | -3.892404E-10 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 17 | -4.210025E-04 | 1.501475E-06 | 2.640553E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.33 | mm | 0.0973 | printed | lens table of Fourth Numerical Embodiment in text.md |
| f_2 | focal length | position 2 | 36.5 | mm | 0.146 | printed | lens table of Fourth Numerical Embodiment in text.md |
| f_3 | focal length | position 3 | 47 | mm | 0.188 | printed | lens table of Fourth Numerical Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Paraxial check: the printed focal length follows only with the power of the diffractive face, so
  its terms count as in the Conventions.
- The last space is not printed. It is the calculated paraxial focus at each setting.
- The table names the changing space behind the diffractive element D17, but its value at the short
  end, -0.5, is that of d18 in the lens table. As d18 the printed focal lengths follow, so it is d18
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
