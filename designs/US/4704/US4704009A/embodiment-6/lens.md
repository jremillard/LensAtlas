# Projection television lens, 107.947 mm F/1.15, embodiment 6

- lens: US4704009A/embodiment-6
- source: US4704009A
- example: Sixth embodiment, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 107.947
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

- Object at a distance of 882.5023 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.9 degrees.
- Image: surface 10, sphere with the radius -2350.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16398.1 | 5 | 1.49383 | asphere |
| 2 | 1137.444 | 112 | air | asphere |
| 3 | 66.306 | 25.7 | 1.49383 | asphere |
| 4 | 862.016 | 11.15 | air | asphere |
| 5 | 244.021 | 13.79 | 1.59143 |  |
| 6 | -216.833 | 52.71 | air |  |
| 7 | -55.657 | 4 | 1.49383 | asphere |
| 8 | 2160.371 | 24.97 | air | asphere |
| 9 | infinity | 11.3 | 1.50701 | face plate of the tube |
| 10 | -2350 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 19486.2 | -8.92777E-09 | 1.24915E-12 | -1.63183E-15 | 7.66087E-20 |
| 2 | 171.83 | 8.53453E-08 | 1.90773E-11 | -4.03086E-15 | 3.42392E-19 |
| 3 | -0.0994145 | -1.25888E-07 | 3.58961E-11 | -1.61421E-14 | 2.25431E-18 |
| 4 | -1014.5 | 5.12807E-07 | 2.0909E-13 | 3.33912E-15 | 2.10826E-18 |
| 7 | -0.16264 | -3.68723E-06 | 2.97716E-09 | -1.72839E-12 | 2.25205E-16 |
| 8 | -153904 | -6.93351E-07 | 9.27006E-10 | -3.94031E-13 | 6.08675E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 107.947 | mm | 0.432 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. The patent does not print its distance. It is calculated from the
  magnification.
- With this magnification the paraxial image lies 10.67 behind the last surface. The table ends at
  11.3. The magnification is printed with few digits, and the best focus of such a fast lens is not
  the paraxial one.
- Light on the axis: up to 95 % of the aperture it meets within about 0.3 mm. The outermost ring
  misses by several mm, because the asphere of surface 4 bends strongly there. A small rounding of
  its terms changes this. The other fields use a smaller part of the aperture and are sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
