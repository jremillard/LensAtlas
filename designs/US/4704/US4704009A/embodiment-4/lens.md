# Projection television lens, 106.039 mm F/1.15, embodiment 4

- lens: US4704009A/embodiment-4
- source: US4704009A
- example: Fourth embodiment, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 106.039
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

- Object at a distance of 868.9614 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.9 degrees.
- Image: surface 10, sphere with the radius -2350.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4087.131 | 8.91 | 1.49383 | asphere |
| 2 | 1179.832 | 112 | air | asphere |
| 3 | 66.561 | 21.3 | 1.49383 | asphere |
| 4 | 1055.444 | 13.42 | air | asphere |
| 5 | 339.916 | 13.6 | 1.59143 |  |
| 6 | -190.262 | 57.63 | air |  |
| 7 | -54.495 | 4 | 1.49383 | asphere |
| 8 | 2316.795 | 18.94 | air | asphere |
| 9 | infinity | 11.3 | 1.50701 | face plate of the tube |
| 10 | -2350 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -105.058 | -2.14658E-09 | 3.96503E-13 | -1.36503E-15 | 4.71382E-20 |
| 2 | 171.773 | 6.0305E-08 | 2.1265E-11 | -4.58825E-15 | 3.19582E-19 |
| 3 | -0.099413 | -5.08379E-08 | 2.23594E-11 | -1.49012E-14 | 4.30892E-18 |
| 4 | -1014.5 | 5.56705E-07 | 5.865E-12 | 5.4357E-15 | 2.10615E-18 |
| 7 | -0.162178 | -5.0057E-06 | 3.29928E-09 | -1.78049E-12 | 2.8415E-16 |
| 8 | -153904 | -1.39105E-06 | 1.1109E-09 | -3.55644E-13 | 4.53993E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 106.039 | mm | 0.424 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. The patent does not print its distance. It is calculated from the
  magnification.
- With this magnification the paraxial image lies 11.08 behind the last surface. The table ends at
  11.3. The magnification is printed with few digits, and the best focus of such a fast lens is not
  the paraxial one.
- The table was read by an AI from the text of the patent and traced before it was taken.
