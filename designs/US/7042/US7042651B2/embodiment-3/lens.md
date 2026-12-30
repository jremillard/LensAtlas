# Zoom lens, 7 elements, 3.33 to 8.73 mm, f/2.8 to 4.85

- lens: US7042651B2/embodiment-3
- source: US7042651B2
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 3.33 to 8.73
- f_number: 2.8 to 4.85
- half_field_deg: 37.5 to 12.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Vari-focal optical system". It has 7 elements
and 6 aspheric surfaces. The focal length is 3.33 to 8.73 mm at f/2.8 to 4.85, with a half field of
37.5 to 12.5 degrees. The table gives 2 positions.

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
| 1 | 3.33 | 2.8 | 37.5 | 5.92 | 0.99 | 1.17 | 0.5079003 |
| 2 | 8.73 | 4.85 | 12.5 | 0.8 | 4.17 | 3.12 | 0.4387991 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.63 | 0.5 | 1.6031 / 60.6 | element 1, asphere |
| 2 | 4.48 | 0.97 | air |  |
| 3 | 7.51 | 0.8 | 1.7552 / 27.5 | element 2 |
| 4 | 66.64 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 3.35 | 1.11 | 1.5831 / 59.4 | element 3, asphere |
| 7 | -11.9 | 0.18 | air |  |
| 8 | 5.02 | 1.07 | 1.6031 / 60.6 | element 4 |
| 9 | -7.11 | 0.5 | 1.7552 / 27.5 | element 5 |
| 10 | 4.21 | d10 | air | asphere |
| 11 | -5.11 | 0.5 | 1.5163 / 64.1 | element 6 |
| 12 | 13.24 | d12 | air | asphere |
| 13 | 6.47 | 1.44 | 1.6204 / 60.3 | element 7 |
| 14 | -6.24 | 0.1 | air | asphere |
| 15 | infinity | 1.44 | 1.5477 / 62.8 | plate |
| 16 | infinity | 0.8 | air |  |
| 17 | infinity | 0.6 | 1.5163 / 64.1 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 5.5039E-03 | -2.5158E-04 | 1.3452E-05 |
| 4 | 0 | 1.2656E-03 | -9.5692E-05 | 7.6969E-06 |
| 6 | 0 | -7.3518E-04 | -1.5748E-04 | -1.2254E-05 |
| 10 | 0 | 1.0627E-02 | 1.1853E-03 | 4.623E-04 |
| 12 | 0 | 3.3734E-04 | -6.6874E-04 | 4.2789E-05 |
| 14 | 0 | 3.3138E-03 | -4.3222E-05 | 9.5167E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.33 | mm | 0.006 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 8.73 | mm | 0.006 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The middle position of the zoom table (5.40 mm) is left out: one of its spaces is misprinted. d4 +
  d10 + d12 is 8.24 there and 8.08 and 8.09 at the ends, and the focal length and the image distance
  do not fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
