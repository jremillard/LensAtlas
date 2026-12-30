# Zoom lens, 10 elements, 1 to 9.73 mm, f/1.85 to 2.12

- lens: US6342973B1/example-1
- source: US6342973B1
- example: Numerical example 1, tables 1 to 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.73
- f_number: 1.85 to 2.12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens". It has 10 elements and 3 aspheric
surfaces. The focal length is 1 to 9.73 mm at f/1.85 to 2.12. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d13 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 0.188 | 3.56 | 1.209 | 0.777 | 1.011181 |
| 2 | 4.72 | 2.16 | 2.764 | 0.984 | 0.525 | 1.461 | 1.009906 |
| 3 | 9.73 | 2.12 | 3.572 | 0.176 | 1.193 | 0.793 | 1.025838 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.559 | 0.23 | 1.846663 / 23.8 | element 1 |
| 2 | 4.737 | 0.98 | 1.696802 / 55.5 | element 2 |
| 3 | -65.436 | 0.04 | air |  |
| 4 | 4.509 | 0.62 | 1.804199 / 46.5 | element 3 |
| 5 | 12.823 | d5 | air |  |
| 6 | 5.405 | 0.14 | 1.834999 / 43 | element 4 |
| 7 | 1.287 | 0.69 | air |  |
| 8 | -1.648 | 0.14 | 1.622994 / 58.1 | element 5 |
| 9 | 1.991 | 0.4 | 1.846663 / 23.8 | element 6 |
| 10 | infinity | d10 | air |  |
| 11 | 2.749 | 0.41 | 1.583129 / 59.5 | element 7, asphere |
| 12 | -23.471 | 0.53 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 4.444 | 0.4 | 1.693504 / 53.3 | element 8, asphere |
| 15 | -3.063 | 0.21 | 1.846663 / 23.8 | element 9 |
| 16 | 8.408 | 0.43 | 1.583129 / 59.5 | element 10 |
| 17 | -2.259 | d17 | air | asphere |
| 18 | infinity | 0.78 | 1.516798 / 64.2 | filter and cover as one block |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -1.122E-02 | 8.24E-03 | -1.887E-02 | 1.09E-02 |
| 14 | 0 | -3.048E-02 | 6.47E-03 | -2.87E-02 | 1.968E-02 |
| 17 | 0 | -4.74E-03 | 2.092E-02 | -5.825E-02 | 4.221E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical example 1, tables 1 to 3, in text.md |
| f_2 | focal length | position 2 | 4.72 | mm | 0.0189 | printed | Numerical example 1, tables 1 to 3, in text.md |
| f_3 | focal length | position 3 | 9.73 | mm | 0.0389 | printed | Numerical example 1, tables 1 to 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1 at the wide end.
- **Doubtful values:** the traced focal lengths are up to 1.2 % shorter than the printed ones and
  the image moves by up to 0.04 over the zoom range. The table gives thicknesses with two decimals
  only, which explains part of it.
- The table was read by an AI from the text of the patent and traced before it was taken.
