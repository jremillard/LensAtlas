# Zoom lens, 9 elements, 5 to 50 mm, f/2.8 to 5.02

- lens: US6069743A/example-2
- source: US6069743A
- example: Example 2 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 50
- f_number: 2.8 to 5.02
- half_field_deg: 32.665 to 3.46
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 4
aspheric surfaces. The focal length is 5 to 50 mm at f/2.8 to 5.02, with a half field of 32.665 to
3.46 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ /
  0.5876 (λ in um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d8 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 2.8 | 32.665 | 0.5 | 28.571 | 11.787 | 3.488 | 5.504 | 1.499579 |
| 2 | 15.79 | 3.81 | 10.68 | 16.512 | 12.559 | 5.425 | 9.904 | 5.47 | 1.486317 |
| 3 | 50 | 5.02 | 3.46 | 28.271 | 0.8 | 0.5 | 16.4 | 3.899 | 1.486247 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.9908 | 3.5 | 1.6968 / 55.53 | element 1, asphere, diffractive |
| 2 | -322.691 | d2 | air |  |
| 3 | 49.93 | 0.8 | 1.7725 / 49.6 | element 2 |
| 4 | 9.194 | 5.6 | air |  |
| 5 | -15.426 | 0.8 | 1.48749 / 70.23 | element 3 |
| 6 | 22.821 | 3.3 | 1.72151 / 29.23 | element 4 |
| 7 | -55.264 | d7 | air | asphere |
| 8 | infinity | d8 | air | stop |
| 9 | 6.632 | 3 | 1.6779 / 55.34 | element 5, asphere |
| 10 | -82.478 | 0.15 | air |  |
| 11 | 10.442 | 0.8 | 1.84666 / 23.78 | element 6 |
| 12 | 5.04 | d12 | air |  |
| 13 | 12.674 | 1.7 | 1.56384 / 60.67 | element 7, asphere |
| 14 | 69.486 | d14 | air |  |
| 15 | infinity | 2 | 1.54771 / 62.84 | element 8 |
| 16 | infinity | 1 | air |  |
| 17 | infinity | 1 | 1.51633 / 64.14 | element 9 |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | 6.92784E-10 | -5.45288E-12 | 4.74908E-14 | 6.30011E-16 |
| 7 | 0 | -4.2384E-05 | 9.7022E-07 | -2.1303E-08 | 1.8952E-10 |
| 9 | 0 | -3.2073E-04 | -4.9873E-06 | 9.0255E-09 | -4.3786E-09 |
| 13 | 0 | -6.7257E-05 | 7.4459E-06 | -6.6145E-07 | 2.4365E-08 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | -4.97758E-04 | -3.55403E-07 | 1.53218E-09 | -1.24456E-11 | 4.5126E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.02 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 15.79 | mm | 0.0632 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.50 | mm | 0.03 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.49 | mm | 0.03 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.49 | mm | 0.03 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent describes the grooves as a layer of zero thickness with the index 1001 and the Abbe
  number -3.45 between its surfaces 1 and 2 (ultra-high index method). The layer is left out here:
  the difference of the two faces, times 1000, is the optical path of the grooves on surface 1.
  Surface numbers behind it are one lower than in the patent. Their focal length, 1004.5 mm, agrees
  with the printed f_DOE = 1004.5043 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
