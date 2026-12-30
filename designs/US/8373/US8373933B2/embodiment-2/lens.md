# Zoom lens, 15 elements, 18.55 to 28.98 mm, f/1.85 to 2.6

- lens: US8373933B2/embodiment-2
- source: US8373933B2
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.55 to 28.98
- f_number: 1.85 to 2.6
- half_field_deg: 33.35 to 22.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including optical system". It has 15 elements and 2 aspheric surfaces. The focal length is 18.55 to
28.98 mm at f/1.85 to 2.6, with a half field of 33.35 to 22.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d18 | d20 | d28 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.55 | 1.85 | 33.35 | 32.02 | 33.58 | 2.17 | 6.19 | 8.94 | 1.1099 |
| 2 | 21.99 | 2.12 | 29 | 23.41 | 30.24 | 6.61 | 7.9 | 14.81 | 1.104 |
| 3 | 28.98 | 2.6 | 22.85 | 12.51 | 21.77 | 16.09 | 6.93 | 25.67 | 1.1036 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.239 | 2.2 | 1.6968 / 55.5 | element 1 |
| 2 | 23.002 | 6.56 | air |  |
| 3 | 48.303 | 1.75 | 1.6968 / 55.5 | element 2 |
| 4 | 28.497 | 7.26 | air |  |
| 5 | -261.631 | 1.8 | 1.65844 / 50.9 | element 3 |
| 6 | 81.947 | 2.32 | air |  |
| 7 | 1439.991 | 3.6 | 1.52996 / 55.8 | element 4, asphere |
| 8 | 486.971 | d8 | air | asphere |
| 9 | 239.472 | 5.95 | 1.54814 / 45.8 | element 5 |
| 10 | -45.702 | 0 | air |  |
| 11 | infinity | 0.16 | air |  |
| 12 | 78.411 | 3.37 | 1.6727 / 32.1 | element 6 |
| 13 | -608.645 | 2.21 | air |  |
| 14 | -57.473 | 2.2 | 1.65844 / 50.9 | element 7 |
| 15 | -138.642 | d15 | air |  |
| 16 | infinity | 0.44 | air | stop |
| 17 | 69.302 | 2.57 | 1.56384 / 60.7 | element 8 |
| 18 | -80.87 | d18 | air |  |
| 19 | 35.058 | 1 | 1.72342 / 38 | element 9 |
| 20 | 22.105 | d20 | air |  |
| 21 | -21.344 | 1.35 | 1.84666 / 23.8 | element 10 |
| 22 | 42.312 | 5.55 | 1.497 / 81.5 | element 11 |
| 23 | -26.437 | 0.15 | air |  |
| 24 | 114.268 | 4 | 1.77071 / 23 | element 12 |
| 25 | -41.575 | 1 | 1.834 / 37.2 | element 13 |
| 26 | 3021.028 | 0.46 | air |  |
| 27 | 1189.872 | 6.47 | 1.497 / 81.5 | element 14 |
| 28 | -26.116 | d28 | air |  |
| 29 | 64.844 | 3.5 | 1.834 / 37.2 | element 15 |
| 30 | -881.733 | 2.52 | air |  |
| 31 | infinity | 30 | 1.51633 / 64.1 |  |
| 32 | infinity | 21 | 1.6968 / 55.5 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 4924.37 | 2.00194E-05 | -4.37081E-08 | 8.87604E-11 | -1.81134E-13 | 0 |
| 8 | 0 | 1.2311E-05 | -3.65955E-08 | 3.61352E-11 | -6.55099E-14 | -7.73723E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.55 | mm | 0.0742 | printed | the lens table of Embodiment 2 |
| f_2 | focal length | position 2 | 21.99 | mm | 0.088 | printed | the lens table of Embodiment 2 |
| f_3 | focal length | position 3 | 28.98 | mm | 0.116 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08373933-2.zmx` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The formula for the aspheric surfaces is a picture, so the text does not show it. The conic
  constant is read the usual way, 0 for a sphere.
