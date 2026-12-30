# Zoom lens, 10 elements, 7.1 to 20.8 mm, f/2.7 to 5.1

- lens: US7239460B2/embodiment-1
- source: US7239460B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.1 to 20.8
- f_number: 2.7 to 5.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Minolta Photo Imaging from the patent "Imaging optical unit and image pickup
apparatus". It has 10 elements and five aspheric surfaces. The focal length is 7.1 to 20.8 mm at
f/2.7 to 5.1. A prism behind the first lens turns the light by 90 degrees, so the camera can be
flat. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d8 | d17 | d21 |
|---|---|---|---|---|---|
| 1 | 7.1 | 2.7 | 24.97 | 2 | 8.66 |
| 2 | 14.6 | 4.16 | 10.12 | 21.19 | 4.32 |
| 3 | 20.8 | 5.1 | 3 | 29.98 | 2.65 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.146 | 0.8 | 1.6935 / 53.34 | element 1 |
| 2 | 9.819 | 3.8 | air | asphere |
| 3 | infinity | 14.3 | 1.84666 / 23.82 | folding prism, drawn straight |
| 4 | infinity | 1.05 | air |  |
| 5 | -44.758 | 0.8 | 1.6968 / 55.46 | element 2 |
| 6 | 15.482 | 0.01 | 1.514 / 42.83 | cement |
| 7 | 15.482 | 3.33 | 1.834 / 37.34 | element 3 |
| 8 | -77.604 | d8 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | 14.309 | 1.67 | 1.72916 / 54.67 | element 4 |
| 11 | 56.703 | 1.89 | air |  |
| 12 | 18.564 | 2.18 | 1.6968 / 55.46 | element 5 |
| 13 | -37.513 | 0.01 | 1.514 / 42.83 | cement |
| 14 | -37.513 | 0.6 | 1.72825 / 28.32 | element 6 |
| 15 | 15.758 | 2.55 | air |  |
| 16 | -11.052 | 1.8 | 1.53048 / 55.72 | element 7, asphere |
| 17 | -9.215 | d17 | air | asphere |
| 18 | -11.544 | 0.8 | 1.62004 / 36.3 | element 8 |
| 19 | -38.3 | 0.1 | air |  |
| 20 | 22.361 | 4.05 | 1.53048 / 55.72 | element 9, asphere |
| 21 | -11.643 | d21 | air | asphere |
| 22 | 7921.062 | 1.2 | 1.72916 / 54.67 | element 10 |
| 23 | 48.388 | 1.27 | air |  |
| 24 | infinity | 1.74 | 1.54426 / 69.6 | plane plate |
| 25 | infinity | 1.28 | air |  |
| 26 | infinity | 0.68 | 1.5168 / 64.2 | plane plate |
| 27 | infinity | 1.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -5.61271E-05 | -7.37943E-07 | 2.53758E-09 | -6.47395E-11 | -6.86746E-13 |
| 16 | 0 | -3.41486E-04 | 5.4877E-07 | 3.09023E-07 | -2.70005E-09 | 0 |
| 17 | 0 | -9.61879E-05 | 2.88638E-06 | 1.20886E-07 | 5.26196E-10 | 0 |
| 20 | 0 | 1.16564E-06 | -1.44263E-06 | 1.24399E-07 | -3.05317E-09 | 4.43934E-11 |
| 21 | 0 | 1.50538E-04 | -2.16088E-06 | 1.75255E-07 | -4.64734E-09 | 6.48892E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 14.6 | mm | 0.06 | printed | Table 1 and paragraph 49 in text.md |
| f_3 | focal length | position 3 | 20.8 | mm | 0.06 | printed | Table 1 and paragraph 49 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.1 | mm | 0.03 | printed | Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.1 | mm | 0.03 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The prism turns the light by 90 degrees. The table is straight, as printed.
- The text gives the focal length of the wide end as 7.1 mm. This table gives 7.30 mm, with the
  image at the printed place and sharp, so 7.1 is probably a rounded or older number and is not
  compared.
- In the middle position the focal length fits (14.60 mm), but the image lies 0.69 mm in front of
  the printed place. One of the three spaces may be misprinted, although their sum is the same as at
  the two ends.
- The patent prints the surface parameter as epsilon = 1 plus the usual conic constant; it is 1
  everywhere, so K is 0.
- The layers of 0.01 mm are cement.
- The table was read by an AI from the text of the patent and traced before it was taken.
