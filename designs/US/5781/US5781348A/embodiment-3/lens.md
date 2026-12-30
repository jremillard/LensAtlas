# Zoom lens, 13 elements, 38.999 to 184.2574 mm, f/3.99 to 11

- lens: US5781348A/embodiment-3
- source: US5781348A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 38.999 to 184.2574
- f_number: 3.99 to 11
- half_field_deg: 29.42 to 6.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 13 elements and 1
aspheric surface. The focal length is 38.999 to 184.2574 mm at f/3.99 to 11, with a half field of
29.42 to 6.55 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.999 | 3.99 | 29.42 | 2.1456 | 5.1188 | 2.454 | 17.9511 | 8.058806 |
| 2 | 75.7249 | 6.29 | 15.43 | 13.907 | 3.4217 | 4.1512 | 10.2425 | 27.9776 |
| 3 | 126.2058 | 8.76 | 9.45 | 22.9667 | 2.2193 | 5.3535 | 5.6195 | 50.66697 |
| 4 | 184.2574 | 11 | 6.55 | 30.2305 | 1.8932 | 5.6796 | 1.8932 | 74.32712 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.737 | 4.039 | 1.48749 / 70.41 | element 1 |
| 2 | -42.8784 | 1.389 | 1.84666 / 23.83 | element 2 |
| 3 | -70.2484 | d3 | air |  |
| 4 | -41.5732 | 1.01 | 1.835 / 42.97 | element 3 |
| 5 | 21.6117 | 0.884 | air |  |
| 6 | 18.8002 | 3.029 | 1.78472 / 25.7 | element 4 |
| 7 | -59.6951 | 0.757 | air |  |
| 8 | -21.9524 | 1.01 | 1.835 / 42.97 | element 5 |
| 9 | 706.2746 | d9 | air |  |
| 10 | 362.5145 | 2.146 | 1.5168 / 64.2 | element 6 |
| 11 | -19.9175 | d11 | air |  |
| 12 | infinity | 2.272 | air | stop |
| 13 | -38.2648 | 1.262 | 1.69666 / 35.07 | element 7, asphere |
| 14 | -63.1068 | 0.884 | air |  |
| 15 | 30.704 | 3.155 | 1.48749 / 70.41 | element 8 |
| 16 | -15.4556 | 1.01 | 1.84666 / 23.83 | element 9 |
| 17 | -26.2986 | 1.767 | air |  |
| 18 | -35.6782 | 1.641 | 1.5096 / 68 | element 10 |
| 19 | -23.4281 | d19 | air |  |
| 20 | -134.0509 | 3.282 | 1.84666 / 23.83 | element 11 |
| 21 | -27.2217 | 1.08 | air |  |
| 22 | -49.4004 | 1.262 | 1.835 / 42.97 | element 12 |
| 23 | 240.5891 | 4.951 | air |  |
| 24 | -15.5276 | 1.515 | 1.835 / 42.97 | element 13 |
| 25 | -105.0734 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.7868 | -2.12247E-05 | -1.34104E-07 | 1.82166E-09 | -2.87798E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.999 | mm | 0.156 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 75.7249 | mm | 0.303 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 126.2058 | mm | 0.505 | printed | Embodiment 3 in text.md |
| f_4 | focal length | position 4 | 184.2574 | mm | 0.737 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the table prints the index 1.38500 for surface 22. With 1.83500, the glass of the other
  surfaces with the Abbe number 42.97, the four focal lengths come out as printed.
- Misprint: the last space 11 is printed 5.7696. The sum of spaces 9 and 11 is 7.5728 at all other
  positions, so it is 5.6796, as in the other examples.
- The second focal length is printed 57.7249 in the table of spaces and 75.72 in the heading;
  75.7249 is meant.
- The four printed image distances (7.9381, 27.8415, 50.9669, 74.9010) are those of example 2 digit
  for digit. The lens gives 8.06, 27.98, 50.67 and 74.33; the calculated ones are used.
- The table was read by an AI from the text of the patent and traced before it was taken.
