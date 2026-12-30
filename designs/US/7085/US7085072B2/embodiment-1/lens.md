# Zoom lens, 5 elements, 3.333 to 5.8903 mm, f/2.7957 to 3.7268

- lens: US7085072B2/embodiment-1
- source: US7085072B2
- example: Embodiment 1, Numerical Data 1 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.333 to 5.8903
- f_number: 2.7957 to 3.7268
- half_field_deg: 37.9 to 19.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Optical path bending optical system and
electronic apparatus using the same". It has 5 elements and 5 aspheric surfaces. The focal length is
3.333 to 5.8903 mm at f/2.7957 to 3.7268, with a half field of 37.9 to 19.45 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d6 | d10 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 3.333 | 2.7957 | 37.9 | 0.85 | 6.75574 | 3.97303 | 0.5 |
| 2 | 4.4267 | 3.2263 | 26.2 | 3.43876 | 2.84989 | 5.29013 | 0.5 |
| 3 | 5.8903 | 3.7268 | 19.45 | 3.85723 | 0.85 | 6.87154 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.67 | 3.5 | 1.8061 / 40.9 | element 1, asphere |
| 2 | infinity | 3.5 | 1.8061 / 40.9 | plate |
| 3 | infinity | d3 | air |  |
| 4 | -56.78 | 0.7 | 1.5673 / 42.8 | element 2, asphere |
| 5 | 3.37 | 1.44 | 1.7552 / 27.5 | element 3 |
| 6 | 8.78 | d6 | air | asphere |
| 7 | infinity | 0 | air | stop |
| 8 | 3.45 | 4.2 | 1.6204 / 60.3 | element 4, asphere |
| 9 | -3.17 | 0.7 | 1.7552 / 27.5 | element 5 |
| 10 | -22.46 | d10 | air | asphere |
| 11 | infinity | 1.44 | 1.5477 / 62.8 | plate |
| 12 | infinity | 0.2 | air |  |
| 13 | infinity | 0.6 | 1.5163 / 64.1 | plate |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.329E-03 | -2.0689E-05 | 7.1586E-07 | -1.1383E-08 |
| 4 | 0 | -3.9348E-03 | 2.9702E-05 | 8.1543E-06 | 0 |
| 6 | 0 | -2.0495E-03 | 1.5796E-04 | 8.5496E-06 | 0 |
| 8 | 0 | -1.1833E-03 | -4.8921E-06 | -1.2371E-06 | 0 |
| 10 | 0 | 5.3926E-03 | 2.1493E-04 | 1.1778E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.333 | mm | 0.0133 | printed | Embodiment 1, Numerical Data 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.5 | mm | 0.08 | printed | Embodiment 1, Numerical Data 1 in text.md |
| f_2 | focal length | position 2 | 4.4267 | mm | 0.0177 | printed | Embodiment 1, Numerical Data 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.5 | mm | 0.08 | printed | Embodiment 1, Numerical Data 1 in text.md |
| f_3 | focal length | position 3 | 5.8903 | mm | 0.0236 | printed | Embodiment 1, Numerical Data 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.5 | mm | 0.08 | printed | Embodiment 1, Numerical Data 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first element is a prism that turns the light by 90 degrees. Surface 2 is its mirror face at
  45 degrees; the light path is unfolded here, so surface 2 is a flat surface inside the glass. The
  patent gives the numbers of surface 1 for the direction behind the mirror; the signs of its radius
  and of its aspheric terms are turned here. With that the entrance surface is concave, the first
  lens group is negative as the text says, and the focal lengths and the image distance fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
