# Projection television lens, 106.061 mm F/1.15, embodiment 3

- lens: US4704009A/embodiment-3
- source: US4704009A
- example: Third embodiment, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 106.061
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

- Object at a distance of 868.983 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.9 degrees.
- Image: surface 10, sphere with the radius -2350.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1370 | 8.91 | 1.49383 | asphere |
| 2 | 1151.265 | 112 | air | asphere |
| 3 | 65.742 | 21 | 1.49383 | asphere |
| 4 | 1159.807 | 9.94 | air | asphere |
| 5 | 374.412 | 13.5 | 1.59143 |  |
| 6 | -192.558 | 57.25 | air |  |
| 7 | -53.484 | 4 | 1.49383 | asphere |
| 8 | -5412.695 | 18.96 | air | asphere |
| 9 | infinity | 11.3 | 1.50701 | face plate of the tube |
| 10 | -2350 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -105.058 | -8.85701E-09 | -4.18169E-13 | -1.4281E-15 | 1.9759E-20 |
| 2 | 171.773 | 5.48652E-08 | 2.24762E-11 | -4.70651E-15 | 2.79996E-19 |
| 3 | -0.099413 | -5.08379E-08 | 2.23594E-11 | -1.49012E-14 | 4.30892E-18 |
| 4 | -1014.5 | 5.44324E-07 | 7.39177E-12 | 5.61455E-15 | 2.03552E-18 |
| 7 | -0.162178 | -4.45342E-06 | 3.3069E-09 | -1.92313E-12 | 2.46073E-16 |
| 8 | -153904 | -1.07453E-06 | 1.03154E-09 | -3.63398E-13 | 4.70098E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 106.061 | mm | 0.424 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. The patent does not print its distance. It is calculated from the
  magnification.
- With this magnification the paraxial image lies 11.09 behind the last surface. The table ends at
  11.3. The magnification is printed with few digits, and the best focus of such a fast lens is not
  the paraxial one.
- The table was read by an AI from the text of the patent and traced before it was taken.
