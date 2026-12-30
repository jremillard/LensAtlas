# Binocular telescope with a one-piece plastic prism, table III

- lens: US5978144A/table-3
- source: US5978144A
- example: Table III, in text.md
- type: telescope
- elements: 6
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope, one half of a pair of binoculars, all of plastic, from a patent of the Hong Kong
Productivity Council. One plastic prism turns the picture upright and has two weakly curved faces
that improve the picture. The prism is listed unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15, the pupil of the eye, diameter 2.6.
- Half field: 3.5 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.8471 | 5 | 1.492 / 57.4 | element 1 |
| 2 | -30.7459 | 0.5 | air |  |
| 3 | -29.6481 | 2.5 | 1.59 / 30.9 | element 2 |
| 4 | -113.5992 | 28.833 | air |  |
| 5 | infinity | 16 | air |  |
| 6 | -4288.4306 | 45.6 | 1.492 / 57.4 | erecting prism with curved faces, unfolded, element 3 |
| 7 | -94.0455 | 2.5996 | air |  |
| 8 | infinity | 6.65 | air |  |
| 9 | infinity | 4.5001 | 1.492 / 57.4 | element 4 |
| 10 | -12.4266 | 0.5 | air |  |
| 11 | -10.3558 | 3 | 1.567 / 34.8 | element 5 |
| 12 | -21.8442 | 0.5 | air |  |
| 13 | 7.6874 | 4.1336 | 1.492 / 57.4 | element 6 |
| 14 | infinity | 11.3 | air |  |
| 15 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 4 | 7.0894579 | 0 |
| 10 | 0 | -3.556337E-04 |
| 13 | -1.6862355 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective | focal length of the objective, surfaces 1 to 4 |  | 82.7 | mm | 0.4 | printed | Table III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 9 and 14 are printed with the radii 7.1533 and 8.7806 mm and the conic constants
  -1.5347441E+10 and -2.0847610E+16. A surface with such a constant is flat for every real ray, so
  both are listed as planes. Traced like this, the light leaves with -1.0 dioptres and stays
  together over the whole pupil. With the bare radii it would leave with -22 dioptres.
- The printed focal length of the eyepiece of 10.2 mm and the magnification of 7.9 are calculated
  from the bare radii (they give 10.19 mm). For real light the eyepiece has 13.1 mm, and the
  telescope magnifies 6.2 times.
- The patent prints an "apparent" field of view 2w of 7 degrees. That is the field in front of the
  telescope.
- The objective follows from the table; the sum of all thicknesses is the printed overall length
  of 131.6163 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
