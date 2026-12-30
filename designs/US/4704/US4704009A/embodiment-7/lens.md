# Projection television lens, 106.333 mm F/1.15, embodiment 7

- lens: US4704009A/embodiment-7
- source: US4704009A
- example: Seventh embodiment, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 106.333
- f_number: 1.15
- half_field_deg: 28.9
- magnification: -0.13
- wavelength_um: 0.546
- reading: AI

## Description

A lens that throws the picture of a cathode ray tube on the screen of a television set, by
Matsushita (Panasonic). It has four lenses in three groups: a weak plastic lens on the side of the
screen, two strong ones in the middle, and one close to the tube that flattens the field. Aspheres
on the plastic lenses give the large aperture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 546 nm, the wavelength of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 869.6503 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.9 degrees.
- Image: surface 10, sphere with the radius -2350.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22696.2 | 8.4 | 1.49383 | asphere |
| 2 | 1098.573 | 112 | air | asphere |
| 3 | 65.412 | 24.91 | 1.49383 | asphere |
| 4 | 931.499 | 7.7 | air | asphere |
| 5 | 347 | 14 | 1.59143 |  |
| 6 | -198.394 | 58.61 | air |  |
| 7 | -56.705 | 4 | 1.49383 | asphere |
| 8 | 2034.267 | 21.17 | air | asphere |
| 9 | infinity | 11.3 | 1.50701 | face plate of the tube |
| 10 | -2350 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 57945.5 | -6.18619E-09 | 2.79437E-13 | -1.46662E-15 | 3.73496E-20 |
| 2 | 171.83 | 7.84608E-08 | 2.02139E-11 | -4.496E-15 | 3.28235E-19 |
| 3 | -0.0994145 | -1.30086E-07 | 2.53125E-11 | -1.72662E-14 | 2.53377E-18 |
| 4 | -1014.5 | 5.34556E-07 | -2.62827E-12 | 3.29229E-15 | 2.4211E-18 |
| 7 | -0.16264 | -4.30942E-06 | 3.06271E-09 | -1.86265E-12 | 2.21247E-16 |
| 8 | -153904 | -9.26936E-07 | 8.96134E-10 | -3.61631E-13 | 5.35283E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 106.333 | mm | 0.425 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. The patent does not print its distance. It is calculated from the
  magnification.
- With this magnification the paraxial image lies 11.05 behind the last surface. The table ends at
  11.3. The magnification is printed with few digits, and the best focus of such a fast lens is not
  the paraxial one.
- Light on the axis: up to 95 % of the aperture it meets within about 0.3 mm. The outermost ring
  misses by several mm, because the asphere of surface 4 bends strongly there. A small rounding of
  its terms changes this. The other fields use a smaller part of the aperture and are sharp.
- Index of the third lens group: missing in this table of the patent. The claim has it, 1.49383, the
  same as in all other embodiments.
- The table was read by an AI from the text of the patent and traced before it was taken.
