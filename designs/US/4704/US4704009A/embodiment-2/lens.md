# Projection television lens, 105.529 mm F/1.15, embodiment 2

- lens: US4704009A/embodiment-2
- source: US4704009A
- example: Second embodiment, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 105.529
- f_number: 1.15
- half_field_deg: 28.9
- magnification: -0.13
- wavelength_um: 0.546
- reading: AI

## Description

A lens that throws the picture of a cathode ray tube on the screen of a television set, by
Matsushita (Panasonic). It has four lenses in three groups: a weak plastic lens on the side of the
screen, two strong ones in the middle, and one close to the tube that flattens the field. Aspheres
on the plastic lenses give the large aperture. A liquid that cools the tube fills the space in front
of it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 546 nm, the wavelength of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 857.6733 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4801.307 | 6.9 | 1.49383 | asphere |
| 2 | 1312.813 | 120 | air | asphere |
| 3 | 84.412 | 22.05 | 1.49383 | asphere |
| 4 | 1816.883 | 12.68 | air | asphere |
| 5 | 1902.01 | 15.4 | 1.59143 |  |
| 6 | -131.907 | 88.24 | air |  |
| 7 | -66.876 | 6 | 1.49383 | asphere |
| 8 | infinity | 3.9 | 1.41000 | cooling liquid |
| 9 | infinity | 11.1 | 1.50701 | face plate of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -5766.55 | 1.64296E-07 | 5.597E-11 | -4.68452E-15 | 2.94115E-19 |
| 2 | 336.183 | 2.60315E-07 | 6.54447E-11 | -6.51488E-15 | 1.26936E-18 |
| 3 | -0.00286337 | -3.94908E-08 | 4.33918E-11 | -1.30657E-14 | 3.55685E-18 |
| 4 | -682.145 | 4.70502E-07 | 3.56131E-11 | 4.9373E-15 | 1.75131E-18 |
| 7 | -2.96204 | -2.48603E-06 | 4.33827E-10 | -1.78309E-13 | -3.32527E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 105.529 | mm | 0.422 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the description prints 1:1.5, the claim with the same table 1:1.15, as in the
  embodiments 3 to 8. 1.15 is used.
- The object is the screen. The patent does not print its distance. It is calculated from the
  magnification.
- With this magnification the paraxial image lies 11.71 behind the last surface. The table ends at
  11.1. The magnification is printed with few digits, and the best focus of such a fast lens is not
  the paraxial one.
- The table was read by an AI from the text of the patent and traced before it was taken.
