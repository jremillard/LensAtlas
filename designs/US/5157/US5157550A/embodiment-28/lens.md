# Vari-focal lens, 6 elements, 7 to 21 mm, f/4

- lens: US5157550A/embodiment-28
- source: US5157550A
- example: Embodiment 28, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7 to 21
- f_number: 4
- half_field_deg: 30.65 to 10.9
- wavelength_um: 0.5876
- reading: AI

## Description

A vari-focal lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 6
elements with 3 aspheric surfaces. The focal length is 7 to 21 mm at f/4, with a half field of 30.65
to 10.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d7 | d10 | d11 |
|---|---|---|---|---|---|---|---|
| 1 | 7 | 4 | 30.65 | 29.833 | 0.6 | 0.8 | 19.13612 |
| 2 | 12 | 4 | not given | 13.843 | 10.846 | 6.544 | 19.13624 |
| 3 | 21 | 4 | 10.9 | 2.994 | 10.21 | 18.029 | 19.13659 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.8825 | 1 | 1.72916 / 54.68 |  |
| 2 | 7.4074 | 4.6 | air |  |
| 3 | -38.8946 | 1 | 1.7725 / 49.66 | asphere |
| 4 | 28.4674 | 2.4 | 1.80518 / 25.43 |  |
| 5 | -101.6261 | d5 | air | asphere |
| 6 | 26.6577 | 2.8 | 1.65844 / 50.86 |  |
| 7 | -661.1244 | d7 | air |  |
| 8 | 24.5819 | 1 | 1.80518 / 25.43 | asphere |
| 9 | 10.905 | 6 | 1.6968 / 56.49 |  |
| 10 | -41.2706 | d10 | air |  |
| 11 | infinity | d11 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 1.0633E-04 | 1.4749E-06 |
| 5 | 0 | 3.9726E-05 | -5.9156E-07 |
| 8 | 0 | -9.5359E-06 | 1.3027E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7 | mm | 0.028 | printed | table |
| f_2 | focal length | position 2 | 12 | mm | 0.048 | printed | table |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aperture stop is the last surface.
- The patent does not print the image distance or the free diameters.
- The table was read by an AI from the text of the patent and traced before it was taken.
