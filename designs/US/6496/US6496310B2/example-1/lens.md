# Wide-angle zoom lens, 15 elements, 17 to 35 mm, f/4

- lens: US6496310B2/example-1
- source: US6496310B2
- example: Numerical example 1, in text.md
- type: wide-angle zoom lens
- elements: 15
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17 to 35
- f_number: 4
- half_field_deg: 51.85 to 32.15
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and optical
apparatus provided with the same". It has 15 elements and 3 aspheric surfaces. The focal length is
17 to 35 mm at f/4, with a half field of 51.85 to 32.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C4 r⁴ + C6 r^6 in mm at the design wavelength
  of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d17 | d19 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 17 | 4 | 51.85 | 17.38 | 2 | 12.56 | 2 | 0.1 | 37 |
| 2 | 24 | 4 | not given | 7.71 | 6.46 | 7.37 | 2.73 | 6.68 | 37 |
| 3 | 35 | 4 | 32.15 | 1 | 10.98 | 1.32 | 4.26 | 17.46 | 37 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.581 | 2 | 1.816 / 46.6 | element 1 |
| 2 | 17.745 | 0.05 | 1.51421 / 50.4 | element 2 |
| 3 | 13.43 | 15.55 | air | asphere |
| 4 | -232.076 | 0.05 | 1.51421 / 50.4 | element 3, asphere |
| 5 | -226.953 | 1.2 | 1.497 / 81.5 | element 4 |
| 6 | 22.58 | 0.53 | air |  |
| 7 | 22.662 | 4.53 | 1.49321 / 65.6 | element 5 |
| 8 | 97.341 | d8 | air |  |
| 9 | 45.059 | 1.2 | 1.80997 / 26.1 | element 6 |
| 10 | 18.068 | 3.87 | 1.5779 / 47.2 | element 7 |
| 11 | -6930.771 | 0.15 | air |  |
| 12 | 35.678 | 3.04 | 1.79536 / 47.2 | element 8 |
| 13 | -107.835 | d13 | air |  |
| 14 | infinity | 0.62 | air | stop |
| 15 | -64.286 | 1.2 | 1.816 / 46.6 | element 9 |
| 16 | 19.502 | 3.08 | 1.808 / 22.8 | element 10 |
| 17 | 151.124 | d17 | air |  |
| 18 | 34.674 | 4.48 | 1.51266 / 66 | element 11 |
| 19 | -29.067 | d19 | air |  |
| 20 | -49 | 1.2 | 1.81224 / 31.3 | element 12, asphere |
| 21 | 23.997 | 6.76 | 1.497 / 81.5 | element 13 |
| 22 | -23.474 | d22 | air |  |
| 23 | 522.224 | 2.26 | 1.63679 / 55.6 | element 14 |
| 24 | -150 | 1.2 | 1.808 / 22.8 | element 15, diffractive |
| 25 | 2444.511 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.775 | 1.298E-06 | -2.917E-08 | 1.014E-10 | -1.746E-13 |
| 4 | -663.822 | -8.701E-06 | 3.645E-08 | -5.646E-11 | 3.401E-14 |
| 20 | 3.757 | -1.657E-05 | -7.414E-09 | 5.325E-11 | 3.491E-13 |

| surface | C4 | C6 |
|---|---|---|
| 24 | -8.614E-07 | 1.207E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17 | mm | 0.085 | printed | Numerical example 1, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37 | mm | 0.102 | printed | Numerical example 1, in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.085 | printed | Numerical example 1, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 37 | mm | 0.144 | printed | Numerical example 1, in text.md |
| f_3 | focal length | position 3 | 35 | mm | 0.085 | printed | Numerical example 1, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 37 | mm | 0.21 | printed | Numerical example 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm.
- Example 2 is left out: its focal lengths come out 5 to 6 % too short, and no single number
  explains it.
- The table was read by an AI from the text of the patent and traced before it was taken.
