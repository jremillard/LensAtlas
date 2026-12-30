# Zoom lens, 7 elements, 4.79 to 13.06 mm, f/2.4 to 4.29

- lens: US7042651B2/embodiment-12
- source: US7042651B2
- example: Embodiment 12 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.79 to 13.06
- f_number: 2.4 to 4.29
- half_field_deg: 32.255 to 10.58
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Vari-focal optical system". It has 7 elements
and 6 aspheric surfaces. The focal length is 4.79 to 13.06 mm at f/2.4 to 4.29, with a half field of
32.255 to 10.58 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.79 | 2.4 | 32.255 | 5.55 | 0.51 | 2.98 | 0.736396 |
| 2 | 7.72 | 3.15 | 18.3 | 2.79 | 0.8 | 5.45 | 0.7333036 |
| 3 | 13.06 | 4.29 | 10.58 | 0.15 | 3.39 | 5.49 | 0.7909386 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.26 | 0.6 | 1.6779 / 55.3 | element 1, asphere |
| 2 | 4.3 | 1.04 | 1.6889 / 31.1 | element 2 |
| 3 | 28.66 | d3 | air |  |
| 4 | infinity | 0.15 | air | stop |
| 5 | 12.14 | 0.63 | 1.497 / 81.5 | element 3, asphere |
| 6 | -8.12 | 0.1 | air |  |
| 7 | 3.37 | 1.42 | 1.7433 / 49.3 | element 4, asphere |
| 8 | -6.33 | 0.69 | 1.6889 / 31.1 | element 5 |
| 9 | 3.35 | d9 | air | asphere |
| 10 | -136.31 | 0.92 | 1.7308 / 40.5 | element 6 |
| 11 | 9.53 | d11 | air | asphere |
| 12 | 10.28 | 1.5 | 1.8061 / 40.9 | element 7 |
| 13 | -12.7 | 1 | air | asphere |
| 14 | infinity | 0.5 | 1.5163 / 64.1 | plate |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.75008 | 2.8206E-05 | 1.5091E-05 | -2.3234E-06 |
| 5 | -10.772 | 1.1765E-04 | 2.0616E-04 | -2.1972E-05 |
| 7 | -0.53133 | 3.2799E-03 | -4.8597E-05 | 2.9707E-05 |
| 9 | -1.4967 | 1.5684E-02 | 6.4902E-04 | 4.4655E-04 |
| 11 | -17.189 | 2.4182E-03 | -2.2193E-04 | 0 |
| 13 | -57.08 | -1.32E-03 | 3.454E-05 | 7.9575E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.79 | mm | 0.006 | printed | Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 7.72 | mm | 0.006 | printed | Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 13.06 | mm | 0.006 | printed | Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A8 of surface 5 is printed as 2.1972 x 10^-5; the negative sign is used: with it light on the axis
  comes together at all three positions (0.05 mm), with the printed sign it misses by up to 1.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
