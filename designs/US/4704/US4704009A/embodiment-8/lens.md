# Projection television lens, 109.777 mm F/1.15, embodiment 8

- lens: US4704009A/embodiment-8
- source: US4704009A
- example: Eighth embodiment, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 109.777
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

- Object at a distance of 885.0519 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.9 degrees.
- Image: surface 10, sphere with the radius -2350.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6624.967 | 5 | 1.49383 | asphere |
| 2 | 1295.518 | 112 | air | asphere |
| 3 | 67.553 | 26.67 | 1.49383 | asphere |
| 4 | 700.262 | 28.17 | air | asphere |
| 5 | 102.267 | 13.7 | 1.59143 |  |
| 6 | infinity | 40.56 | air |  |
| 7 | -54.823 | 4 | 1.49383 | asphere |
| 8 | -844.766 | 26.95 | air | asphere |
| 9 | infinity | 11.3 | 1.50701 | face plate of the tube |
| 10 | -2350 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 6176.11 | -5.29692E-08 | -4.16941E-12 | -2.52947E-15 | 1.45964E-19 |
| 2 | 171.83 | 1.49753E-08 | 4.54207E-12 | -3.92648E-15 | 2.01987E-19 |
| 3 | -0.0994145 | -9.15626E-08 | 3.44734E-11 | -1.58656E-14 | 7.0983E-19 |
| 4 | -1014.5 | 4.06665E-07 | -2.75475E-11 | -5.21818E-15 | 2.00138E-18 |
| 7 | -0.16264 | -3.19564E-06 | 2.35554E-09 | -1.29075E-12 | 2.66089E-16 |
| 8 | -153904 | -8.33234E-07 | 1.08978E-09 | -4.28388E-13 | 6.10697E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 109.777 | mm | 0.439 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. The patent does not print its distance. It is calculated from the
  magnification.
- With this magnification the paraxial image lies 10.63 behind the last surface. The table ends at
  11.3. The magnification is printed with few digits, and the best focus of such a fast lens is not
  the paraxial one.
- Light on the axis: up to 95 % of the aperture it meets within about 0.3 mm. The outermost ring
  misses by several mm, because the asphere of surface 4 bends strongly there. A small rounding of
  its terms changes this. The other fields use a smaller part of the aperture and are sharp.
- Asphere of surface 8: the text of the patent has A8 = -4.28388 x 10^13, which is a misprint for
  10^-13.
- The table was read by an AI from the text of the patent and traced before it was taken.
