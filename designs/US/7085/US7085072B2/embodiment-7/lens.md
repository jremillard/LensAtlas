# Zoom lens, 7 elements, 3.333 to 7.7641 mm, f/2.8 to 3.9293

- lens: US7085072B2/embodiment-7
- source: US7085072B2
- example: Embodiment 7, Numerical Data 7 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.333 to 7.7641
- f_number: 2.8 to 3.9293
- half_field_deg: 38.45 to 15.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Optical path bending optical system and
electronic apparatus using the same". It has 7 elements and 7 aspheric surfaces. The focal length is
3.333 to 7.7641 mm at f/2.8 to 3.9293, with a half field of 38.45 to 15.1 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d3 | d6 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.333 | 2.8 | 38.45 | 0.85 | 7.24461 | 4.06009 | 0.85 | 0.5 |
| 2 | 5.0871 | 3.4207 | 23.45 | 1.38531 | 3.6807 | 5.8313 | 2.10737 | 0.5 |
| 3 | 7.7641 | 3.9293 | 15.1 | 0.85 | 0.85 | 4.34776 | 6.95693 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.05 | 3.5 | 1.8061 / 40.9 | element 1, asphere |
| 2 | infinity | 3.5 | 1.8061 / 40.9 | plate |
| 3 | infinity | d3 | air |  |
| 4 | -4.1 | 0.7 | 1.5225 / 59.8 | element 2, asphere |
| 5 | 7.15 | 1.12 | 1.7552 / 27.5 | element 3 |
| 6 | -48.26 | d6 | air | asphere |
| 7 | infinity | 0 | air | stop |
| 8 | 3.97 | 3.11 | 1.4875 / 70.2 | element 4, asphere |
| 9 | -16.84 | 0.1 | air |  |
| 10 | 6.81 | 1.26 | 1.6204 / 60.3 | element 5, asphere |
| 11 | -5.19 | 0.79 | 1.6668 / 33.1 | element 6 |
| 12 | 5.46 | d12 | air | asphere |
| 13 | 11.96 | 1.17 | 1.4875 / 70.2 | element 7 |
| 14 | -22.2 | d14 | air | asphere |
| 15 | infinity | 1.44 | 1.5477 / 62.8 | plate |
| 16 | infinity | 0.2 | air |  |
| 17 | infinity | 0.6 | 1.5163 / 64.1 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.0584E-03 | -4.4786E-06 | -1.7925E-07 | 7.6439E-09 |
| 4 | 0 | 1.3994E-04 | 8.8418E-05 | 6.4611E-06 | 0 |
| 6 | 0 | 6.1311E-04 | 2.2561E-05 | 1.5375E-06 | 0 |
| 8 | 0 | -4.3056E-04 | -2.4122E-05 | 1.3567E-06 | 0 |
| 10 | 0 | -2.114E-03 | -1.4321E-04 | -3.1103E-05 | 0 |
| 12 | 0 | 1.7698E-03 | -7.412E-05 | -4.2967E-06 | 0 |
| 14 | 0 | -5.3803E-04 | -1.3411E-05 | 2.6546E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.333 | mm | 0.0133 | printed | Embodiment 7, Numerical Data 7 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.5 | mm | 0.08 | printed | Embodiment 7, Numerical Data 7 in text.md |
| f_2 | focal length | position 2 | 5.0871 | mm | 0.0203 | printed | Embodiment 7, Numerical Data 7 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.5 | mm | 0.08 | printed | Embodiment 7, Numerical Data 7 in text.md |
| f_3 | focal length | position 3 | 7.7641 | mm | 0.0311 | printed | Embodiment 7, Numerical Data 7 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.5 | mm | 0.08 | printed | Embodiment 7, Numerical Data 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first element is a prism that turns the light by 90 degrees. Surface 2 is its mirror face at
  45 degrees; the light path is unfolded here, so surface 2 is a flat surface inside the glass. The
  patent gives the numbers of surface 1 for the direction behind the mirror; the signs of its radius
  and of its aspheric terms are turned here. With that the entrance surface is concave, the first
  lens group is negative as the text says, and the focal lengths and the image distance fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
