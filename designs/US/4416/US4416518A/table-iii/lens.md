# Zoom lens, 10 elements, 7.9 mm, f/1.8

- lens: US4416518A/table-iii
- source: US4416518A
- example: TABLE III and TABLE IV in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.9
- f_number: 1.8
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Philips with aspheric surfaces on the moving elements, so that each moving group is a
single lens. It is one position of an eightfold zoom for small film formats and television tubes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.145 | 2.935 | 1.723153 / 29.26 | element 1 |
| 2 | 46.191 | 11.768 | 1.622857 / 60.11 | element 2 |
| 3 | -248.84 | 0.05 | air |  |
| 4 | 63.147 | 5.243 | 1.622857 / 60.11 | element 3 |
| 5 | 135.414 | 2.507 | air |  |
| 6 | -19.756 | 0.688 | 1.591288 / 60.94 | element 4 |
| 7 | 11.786 | 3.279 | air | asphere |
| 8 | 237.568 | 1.68 | 1.584777 / 40.53 | element 5, asphere |
| 9 | -51.002 | 59.431 | air |  |
| 10 | 42.857 | 2.329 | 1.584777 / 40.53 | element 6, asphere |
| 11 | -31.066 | 7.373 | air |  |
| 12 | 550.809 | 3.487 | 1.622857 / 60.11 | element 7 |
| 13 | -16.221 | 0.04 | air |  |
| 14 | -401.781 | 0.788 | 1.812529 / 25.3 | element 8 |
| 15 | 13.928 | 1.259 | air |  |
| 16 | 42.759 | 2.2 | 1.622857 / 60.11 | element 9 |
| 17 | -26.586 | 0.05 | air |  |
| 18 | infinity | 26.5 | 1.518727 / 64.04 | element 10 |
| 19 | infinity | 4.25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.864111 | -1.01718E-04 | -1.33362E-07 | -1.23607E-08 | 1.19575E-10 |
| 8 | -0.0687745 | 2.05245E-06 | -4.29973E-08 | 1.41858E-09 | -1.73662E-11 |
| 10 | -5.06288 | -7.45166E-05 | -2.89507E-07 | 1.75248E-09 | -5.15778E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.9 | mm | 0.0316 | printed | TABLE III and TABLE IV in text.md |
| bf | paraxial focus from the last surface |  | 4.25 | mm | 0.0474 | printed | TABLE III and TABLE IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Claim 10 prints the radius of surface 9 as -51.022. The table is kept.
- The patent does not name the wavelength of the indices. They are those of the e line: 1.622857
  with the Abbe number 60.11 is the glass SK16, which has 1.62286 and 60.1 there, and 1.62041 at the
  d line.
- Aperture: F/1.8 is printed in the claims, with this table.
- The patent gives a zoom range of 7.9 to 64 mm; the spaces of the other positions are only a
  drawing.
- C is the curvature at the vertex, lambda the conic constant K, and epsilon 2 to 5 are the terms of
  the powers 4, 6, 8 and 10. The formula itself is an image in the text; with this reading the focal
  length, the image distance and the sharpness come out right.
- Surfaces 18 and 19 are the prism that splits the colors, unfolded.
- The table was read by an AI from the text of the patent and traced before it was taken.
