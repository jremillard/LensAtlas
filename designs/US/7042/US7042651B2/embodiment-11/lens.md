# Zoom lens, 7 elements, 3.33 to 10 mm, f/2.8 to 5.2

- lens: US7042651B2/embodiment-11
- source: US7042651B2
- example: Embodiment 11 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.33 to 10
- f_number: 2.8 to 5.2
- half_field_deg: 32.29 to 10.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Vari-focal optical system". It has 7 elements
and 6 aspheric surfaces. The focal length is 3.33 to 10 mm at f/2.8 to 5.2, with a half field of
32.29 to 10.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 3.33 | 2.8 | 32.29 | 6.53 | 0.8 | 1.62 | 0.4931012 |
| 2 | 5.77 | 3.84 | 18.995 | 3.4 | 1.74 | 3.82 | 0.4448083 |
| 3 | 10 | 5.2 | 10.85 | 0.8 | 4.98 | 3.17 | 0.3650199 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.89 | 0.5 | 1.6204 / 60.3 | element 1, asphere |
| 2 | 2.98 | 0.88 | air |  |
| 3 | 5.23 | 0.88 | 1.7552 / 27.5 | element 2 |
| 4 | 13.77 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 2.79 | 1.02 | 1.6385 / 55.4 | element 3, asphere |
| 7 | -17.17 | 0.1 | air |  |
| 8 | 7.32 | 0.79 | 1.6204 / 60.3 | element 4 |
| 9 | -5.9 | 0.5 | 1.74 / 28.3 | element 5 |
| 10 | 3.9 | d10 | air | asphere |
| 11 | -28.77 | 0.5 | 1.4875 / 70.2 | element 6 |
| 12 | 4.65 | d12 | air | asphere |
| 13 | 8.95 | 1.45 | 1.6204 / 60.3 | element 7 |
| 14 | -5.55 | 0.1 | air | asphere |
| 15 | infinity | 1.44 | 1.5477 / 62.8 | plate |
| 16 | infinity | 0.8 | air |  |
| 17 | infinity | 0.6 | 1.5163 / 64.1 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.353E-03 | -1.3909E-04 | 2.9292E-06 |
| 4 | 0 | -3.7319E-04 | -2.0287E-05 | -2.9914E-05 |
| 6 | 0 | -1.0997E-03 | -6.8993E-05 | -7.0612E-05 |
| 10 | 0 | 1.6914E-02 | 2.3905E-03 | 1.524E-03 |
| 12 | 0 | 4.4861E-03 | -2.0142E-03 | 2.967E-04 |
| 14 | 0 | 1.4744E-03 | 9.6921E-05 | -6.2413E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.33 | mm | 0.006 | printed | Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 5.77 | mm | 0.006 | printed | Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.006 | printed | Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
