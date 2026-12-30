# Projection lens, 5 elements, 7.9 mm, f/2.99

- lens: US7885009B2/example-12
- source: US7885009B2
- example: Table 12 in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.9
- f_number: 2.99
- half_field_deg: 30.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 5 elements and 4 aspheric surfaces. The focal length is 7.9 mm at f/2.99, with a half field of
30.4 degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 890 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 675.607 | 0.75 | 1.8061 / 40.9 | element 1, asphere |
| 2 | 6.876 | 6.041 | air | asphere |
| 3 | infinity | 2.449 | air | stop |
| 4 | 27.382 | 1.707 | 1.8 / 29.8 | element 2 |
| 5 | -12.745 | 0.5 | air |  |
| 6 | infinity | 5.833 | air |  |
| 7 | -52.038 | 0.75 | 1.8467 / 23.8 | element 3 |
| 8 | 7.231 | 4.51 | 1.497 / 81.5 | element 4 |
| 9 | -8.522 | 3.122 | air |  |
| 10 | 19.968 | 3.093 | 1.7432 / 49.3 | element 5, asphere |
| 11 | -136.899 | 2.549 | air | asphere |
| 12 | infinity | 11.5 | 1.9037 / 31.3 | glass block or cover glass |
| 13 | infinity | 2.1 | 1.5168 / 64.2 | glass block or cover glass |
| 14 | infinity | 0.0004429439 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 3.0065E-02 | -2.1308E-02 | 1.0388E-02 | -1.0298E-03 | -7.5941E-04 | 2.5798E-04 | -2.3945E-05 | -2.0983E-06 | 3.8468E-07 | -2.9431E-08 | 8.1667E-08 | -2.7393E-08 | 2.5079E-09 | -1.2707E-30 | -1.2679E-33 | -3.707E-27 | -4.5932E-29 | -4.5932E-31 |
| 2 | -1 | 3.3509E-02 | -2.3026E-02 | 1.1119E-02 | -1.1464E-03 | -4.2879E-04 | 4.5694E-04 | -2.2118E-04 | -6.4569E-06 | 2.008E-05 | 1.2501E-06 | -1.7752E-06 | 1.9987E-07 | 5.4854E-29 | 1.4228E-32 | -6.0386E-25 | -4.5932E-27 | -4.5932E-29 | -4.5932E-31 |
| 10 | -1 | 9.9995E-04 | -1.5633E-03 | 6.0436E-04 | -1.551E-04 | 5.9293E-06 | 3.4696E-06 | -7.4904E-09 | -1.3559E-07 | 6.2793E-09 | 1.9028E-09 | -1.6003E-10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | -1 | 3.2641E-04 | -8.18E-04 | 1.1126E-04 | -2.9772E-05 | 3.6189E-06 | -3.8343E-07 | 1.5346E-08 | 4.5822E-08 | -1.2373E-08 | 8.6853E-10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.9 | mm | 0.0316 | printed | Table 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent has two masks, surfaces 3 and 6, and does not say which one is the stop. Used is
  surface 3, the one nearer to the place where the chief rays cross the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
