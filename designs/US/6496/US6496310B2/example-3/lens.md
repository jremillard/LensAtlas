# Wide-angle zoom lens, 13 elements, 17 to 35 mm, f/4

- lens: US6496310B2/example-3
- source: US6496310B2
- example: Numerical example 3, in text.md
- type: wide-angle zoom lens
- elements: 13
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
apparatus provided with the same". It has 13 elements and 3 aspheric surfaces. The focal length is
17 to 35 mm at f/4, with a half field of 51.85 to 32.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 in mm at the design
  wavelength of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A negative
  C2 focuses.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d17 | d19 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 17 | 4 | 51.85 | 18.3 | 2 | 11.57 | 2.53 | 37.58 |
| 2 | 24 | 4 | not given | 8.17 | 6.05 | 6.72 | 3.33 | 44.41 |
| 3 | 35 | 4 | 32.15 | 1 | 10.2 | 1.32 | 4.89 | 55.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.757 | 2 | 1.816 / 46.6 | element 1, diffractive |
| 2 | 18.151 | 0.05 | 1.51421 / 50.4 | element 2 |
| 3 | 13.338 | 16.59 | air | asphere |
| 4 | 293037.245 | 0.05 | 1.51421 / 50.4 | element 3, asphere |
| 5 | 1105.432 | 1.2 | 1.497 / 81.5 | element 4 |
| 6 | 25.584 | 0.22 | air |  |
| 7 | 25.234 | 5.96 | 1.57573 / 37.9 | element 5 |
| 8 | 67.58 | d8 | air |  |
| 9 | 39.874 | 1.2 | 1.81163 / 29.7 | element 6 |
| 10 | 16.983 | 3.87 | 1.58939 / 57.6 | element 7 |
| 11 | 474.17 | 0.15 | air |  |
| 12 | 37.934 | 2.95 | 1.80069 / 47 | element 8 |
| 13 | -130.338 | d13 | air |  |
| 14 | infinity | 0.64 | air | stop |
| 15 | -67.63 | 1.2 | 1.81515 / 42 | element 9 |
| 16 | 24.221 | 2.91 | 1.808 / 22.8 | element 10 |
| 17 | 231.164 | d17 | air |  |
| 18 | 30.315 | 4.46 | 1.49923 / 68.1 | element 11 |
| 19 | -28.222 | d19 | air |  |
| 20 | -53.423 | 1.2 | 1.81289 / 33.2 | element 12, asphere |
| 21 | 20.356 | 5.92 | 1.497 / 81.5 | element 13 |
| 22 | -27.711 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.792 | -6.308E-07 | -2.663E-08 | 7.265E-11 | -1.74E-13 |
| 4 | 24030498.45 | -3.047E-06 | 1.018E-08 | -1.65E-11 | 8.377E-15 |
| 20 | 3.28 | -1.689E-05 | -3.948E-08 | -2E-10 | -2.306E-13 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | 5.5E-05 | 3.246E-07 | -3.355E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17 | mm | 0.085 | printed | Numerical example 3, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37.58 | mm | 0.102 | printed | Numerical example 3, in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.085 | printed | Numerical example 3, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 44.41 | mm | 0.144 | printed | Numerical example 3, in text.md |
| f_3 | focal length | position 3 | 35 | mm | 0.085 | printed | Numerical example 3, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 55.1 | mm | 0.21 | printed | Numerical example 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the patent prints the phase as (2π/λ)(C2 h² + C4 h⁴ + ...). The printed focal
  lengths follow with these numbers, so they are optical path in mm.
- **Misprint corrected:** radius of surface 8 from 87.58 to 67.58. With it the three focal lengths
  and the three image distances come out as printed; as printed they are up to 8 % and 7.6 mm off.
- The table was read by an AI from the text of the patent and traced before it was taken.
