# Zoom lens, 8 elements, 5.01 to 15 mm, f/2.8 to 3.9

- lens: US6069743A/example-9
- source: US6069743A
- example: Example 9 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.01 to 15
- f_number: 2.8 to 3.9
- half_field_deg: 31.4 to 11.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 5.01 to 15 mm at f/2.8 to 3.9, with a half field of 31.4 to
11.55 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d7 | d8 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.01 | 2.8 | 31.4 | 0.549 | 7.598 | 4.464 | 1.615 | 4.37 | 1.00057 |
| 2 | 10.1 | 3.5 | 16.85 | 4.941 | 3.205 | 1.572 | 2.544 | 6.23 | 1.003743 |
| 3 | 15 | 3.9 | 11.55 | 7.304 | 0.842 | 0.8 | 2.33 | 7.42 | 0.9996472 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.906325 | 3.71 | 1.49241 / 57.66 | element 1, asphere, diffractive |
| 2 | -78.405 | d2 | air |  |
| 3 | 39.186 | 0.75 | 1.72916 / 54.68 | element 2 |
| 4 | 6.205 | 3.98 | air |  |
| 5 | -10.31 | 1.8 | 1.48749 / 70.23 | element 3 |
| 6 | 10.993 | 1.7 | 1.84666 / 23.78 | element 4 |
| 7 | 40.312 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 4.771 | 3.21 | 1.58913 / 61.14 | element 5, asphere |
| 10 | -20.336 | 0.25 | air |  |
| 11 | 10.652 | 0.77 | 1.84666 / 23.78 | element 6 |
| 12 | 3.904 | d12 | air |  |
| 13 | 8.125 | 1.86 | 1.6968 / 55.53 | element 7 |
| 14 | -43.414 | d14 | air |  |
| 15 | infinity | 2.88 | 1.51633 / 64.14 | element 8 |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | -2.8905E-09 | -1.1938E-10 | -4.7162E-12 | -3.2002E-13 |
| 9 | 0 | -1.2117E-03 | -4.3851E-07 | -3.645E-06 | 1.1675E-07 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | -6.12253E-04 | -6.2452E-06 | 5.7781E-08 | -8.366E-10 | 1.027E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.01 | mm | 0.02 | printed | Example 9 in text.md |
| f_2 | focal length | position 2 | 10.1 | mm | 0.0404 | printed | Example 9 in text.md |
| f_3 | focal length | position 3 | 15 | mm | 0.06 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent describes the grooves as a layer of zero thickness with the index 1001 and the Abbe
  number -3.45 between its surfaces 1 and 2 (ultra-high index method). The layer is left out here:
  the difference of the two faces, times 1000, is the optical path of the grooves on surface 1.
  Surface numbers behind it are one lower than in the patent. Their focal length, 816.66 mm, agrees
  with the printed f_DOE = 816.8517 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
