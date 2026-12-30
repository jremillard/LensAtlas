# Zoom lens, 11 elements, 5 to 59.979 mm, f/2.8 to 3

- lens: US6069743A/example-11
- source: US6069743A
- example: Example 11 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 59.979
- f_number: 2.8 to 3
- half_field_deg: 31.45 to 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements and
3 aspheric surfaces. The focal length is 5 to 59.979 mm at f/2.8 to 3, with a half field of 31.45 to
2.9 degrees. The table gives 3 positions.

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
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d13 | d15 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 2.8 | 31.45 | 1 | 24.174 | 3 | 8.661 | 6.22 | 1.993969 |
| 2 | 17.296 | 3.1 | 10.05 | 14.897 | 10.277 | 1 | 7.34 | 9.54 | 2.00521 |
| 3 | 59.979 | 3 | 2.9 | 24.175 | 1 | 1 | 11.549 | 5.31 | 2.01121 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.077 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 36.605 | 1 | air |  |
| 3 | 38.30754 | 6 | 1.734 / 51.47 | element 2, asphere, diffractive |
| 4 | -216.687 | 0.15 | air |  |
| 5 | 28.197 | 3.6 | 1.713 / 53.87 | element 3 |
| 6 | 81.311 | d6 | air |  |
| 7 | 53.167 | 0.9 | 1.83481 / 42.72 | element 4 |
| 8 | 8.6 | 3.6 | air |  |
| 9 | -17.348 | 0.9 | 1.62041 / 60.29 | element 5 |
| 10 | 8.571 | 0.5 | air |  |
| 11 | 9.76 | 2.5 | 1.84666 / 23.78 | element 6 |
| 12 | 45.93 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 13.005 | 2.5 | 1.48749 / 70.23 | element 7, asphere |
| 15 | 184.81 | d15 | air |  |
| 16 | 13.292 | 0.9 | 1.84666 / 23.78 | element 8 |
| 17 | 6.97 | 7 | 1.6968 / 55.53 | element 9 |
| 18 | -51.913 | d18 | air | asphere |
| 19 | infinity | 2 | 1.54771 / 62.84 | element 10 |
| 20 | infinity | 1 | air |  |
| 21 | infinity | 1 | 1.51633 / 64.14 | element 11 |
| 22 | infinity | d22 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.1076E-10 | -1.7841E-13 | 2.7891E-16 | 0 |
| 14 | 0 | -1.0703E-04 | 1.0366E-05 | -1.0489E-06 | 3.7413E-08 |
| 18 | 0 | 1.0789E-04 | 2.0683E-06 | -1.9709E-07 | 5.2019E-09 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 3 | -1.90802E-04 | 1.32454E-08 | 1.23035E-10 | -3.11928E-13 | -2.02495E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.02 | printed | Example 11 in text.md |
| f_2 | focal length | position 2 | 17.296 | mm | 0.0692 | printed | Example 11 in text.md |
| f_3 | focal length | position 3 | 59.979 | mm | 0.24 | printed | Example 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The Abbe number of the third lens is printed with a wrong letter, ".theta.d4 = 53.87".
- The patent describes the grooves as a layer of zero thickness with the index 1001 and the Abbe
  number -3.45 between its surfaces 3 and 4 (ultra-high index method). The layer is left out here:
  the difference of the two faces, times 1000, is the optical path of the grooves on surface 3.
  Surface numbers behind it are one lower than in the patent. Their focal length, 2620.5 mm, agrees
  with the printed f_DOE = 2620.5162 mm.
- A6 of surface 15 of the patent is printed as -1.0366 x 10^-5 and was read with the opposite sign:
  only then do the rays of the full aperture meet.
- The Abbe number of the first lens is printed as -23.78; the minus sign is a misprint.
- The table was read by an AI from the text of the patent and traced before it was taken.
