# Camera lens for stereo pictures, 5 elements, 7.1 mm, f/2.8

- lens: US9239514B2/embodiment-4
- source: US9239514B2
- example: Embodiment 4, Tables 7 and 8, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.1
- f_number: 2.8
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Sony for stereo pictures with one lens. Two polarizers beside each other at the
stop divide the pupil into a left and a right half.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.327 | 0.6 | 1.53 / 55.8 | element 1, asphere |
| 2 | 10.794 | 0.4 | air | asphere |
| 3 | infinity | 0.1 | 1.52 / 64.2 | polarizer plate, stop |
| 4 | infinity | 0.3 | air |  |
| 5 | 3.714 | 0.7 | 1.53 / 55.8 | element 2, asphere |
| 6 | -79.188 | 0.05 | air | asphere |
| 7 | 14.067 | 0.6 | 1.61 / 27.0 | element 3, asphere |
| 8 | 3.092 | 1.375 | air | asphere |
| 9 | 11.512 | 1.282 | 1.53 / 55.8 | element 4, asphere |
| 10 | -4.888 | 2.535 | air | asphere |
| 11 | -2.261 | 0.503 | 1.53 / 55.8 | element 5, asphere |
| 12 | -36.736 | 0.223 | air | asphere |
| 13 | infinity | 0.109 | 1.52 / 64.2 | cover glass plate |
| 14 | infinity | 0.223 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.55 | -1.71E-03 | 2.36E-04 | 3.98E-05 | 5.66E-05 |
| 2 | 0.779 | -1.77E-03 | 2.47E-05 | 4.03E-04 | 4.74E-05 |
| 5 | -0.275 | 4.73E-03 | -2.55E-03 | 1.28E-03 | -7.17E-06 |
| 6 | 1 | 6.28E-03 | -1.12E-03 | 5.91E-04 | 2.14E-04 |
| 7 | -1 | -2.01E-02 | 9.96E-03 | -2.32E-03 | 2.64E-04 |
| 8 | -1 | -2.3E-02 | 1.16E-02 | -2.78E-03 | 2.97E-04 |
| 9 | -1 | -6.65E-03 | -2.45E-04 | 1.15E-05 | 7.98E-08 |
| 10 | 0.316 | -2.6E-03 | -5.48E-04 | 1.51E-05 | -3.38E-08 |
| 11 | -0.774 | -3.29E-03 | 2.7E-04 | -1.48E-05 | 3.41E-06 |
| 12 | 1 | -6.01E-03 | -1.7E-04 | 1.01E-05 | 1.98E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.1 | mm | 0.096 | printed | lens table of Embodiment 4, Tables 7 and 8 in text.md |
| im | paraxial image distance from the last surface |  | 0.223 | mm | 0.04 | printed | the last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table 7 prints the glass of the polarizer plate (1.52 / 64.2) in line 4. It is read in line 3: a
  plate 0.1 mm thick at the stop, and air behind it. As printed, the plate would touch the next lens
  and the focal length would be -11 mm; read this way it is 7.17 mm, and the image is sharp.
  Embodiments 1 to 3 have air behind the plate too.
- The focal length of the table is 7.174 mm, the patent prints 7.1 mm: the indices are printed with
  two decimals only.
- The table was read by an AI from the text of the patent and traced before it was taken.
