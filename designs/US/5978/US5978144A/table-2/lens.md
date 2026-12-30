# Binocular telescope with a one-piece plastic prism, table II

- lens: US5978144A/table-2
- source: US5978144A
- example: Table II, in text.md
- type: telescope
- elements: 5
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope, one half of a pair of binoculars, all of plastic, from a patent of the Hong Kong
Productivity Council. One plastic prism turns the picture upright. The prism is listed unfolded.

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
| 1 | 49.75 | 5 | 1.492 / 57.4 | element 1 |
| 2 | -32.1303 | 0.5 | air |  |
| 3 | -31.204 | 2.5 | 1.59 / 30.9 | element 2 |
| 4 | -99.9123 | 28.833 | air |  |
| 5 | infinity | 16 | air |  |
| 6 | infinity | 45.6 | 1.492 / 57.4 | erecting prism, unfolded |
| 7 | infinity | 1.8476 | air |  |
| 8 | infinity | 6.8956 | air |  |
| 9 | infinity | 4.5001 | 1.492 / 57.4 | element 3 |
| 10 | -12.4266 | 0.5 | air |  |
| 11 | -10.3558 | 3 | 1.567 / 34.8 | element 4 |
| 12 | -21.8442 | 0.5 | air |  |
| 13 | 7.6874 | 4.1336 | 1.492 / 57.4 | element 5 |
| 14 | infinity | 11.3 | air |  |
| 15 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 4 | 1.2623941 | 0 |
| 10 | 0 | -3.556337E-04 |
| 13 | -1.6862355 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective | focal length of the objective, surfaces 1 to 4 |  | 82.0 | mm | 0.4 | printed | Table II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: radius 4 is printed as 99.9123 without a minus sign. With the minus sign the
  focal length of the objective is 81.8 mm (printed 82.0), without it 933 mm.
- The indices of surfaces 1, 3, 9 and 11 are missing in table II. They are taken from table III,
  where the same Abbe numbers have the indices 1.492, 1.590 and 1.567.
- Surfaces 9 and 14 are printed with the radii 7.1533 and 8.7806 mm and the conic constants
  -1.5347441E+10 and -2.0847610E+16. A surface with such a constant is flat for every real ray, so
  both are listed as planes. Traced like this, the light leaves with -1.5 dioptres and stays
  together over the whole pupil. With the bare radii it would leave with -22 dioptres.
- The printed focal length of the eyepiece of 10.2 mm and the magnification of 7.7 are calculated
  from the bare radii (they give 10.19 mm). For real light the eyepiece has 13.1 mm, and the
  telescope magnifies 6.2 times.
- The patent prints an "apparent" field of view 2w of 7 degrees. That is the field in front of the
  telescope.
- The objective follows from the table; the sum of all thicknesses is the printed overall length
  of 131.11 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
