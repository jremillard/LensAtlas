# Projection television lens, 98.082 mm F/1.2, embodiment 1

- lens: US4704009A/embodiment-1
- source: US4704009A
- example: First embodiment, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 98.082
- f_number: 1.2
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

- Object at a distance of 785.6878 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1280.017 | 8.74 | 1.49383 | asphere |
| 2 | 788.351 | 111.906 | air | asphere |
| 3 | 63.65 | 21.54 | 1.49383 | asphere |
| 4 | 1059.977 | 9.1 | air | asphere |
| 5 | 352.492 | 12.72 | 1.59143 |  |
| 6 | -174.508 | 59.39 | air |  |
| 7 | -55.751 | 5.89 | 1.49383 | asphere |
| 8 | -1396.607 | 17.7 | air | asphere |
| 9 | infinity | 11.3 | 1.50701 | face plate of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -105.082 | 7.63139E-08 | 1.51074E-11 | -5.37271E-15 | 1.40373E-19 |
| 2 | -0.0438641 | 1.98038E-07 | 4.97534E-11 | -1.0539E-14 | 5.96385E-19 |
| 3 | -0.194627 | -8.07044E-08 | 2.13916E-11 | -1.53137E-14 | 4.36742E-18 |
| 4 | -1014.49 | 5.85368E-07 | 6.58807E-12 | 7.00464E-15 | 2.12344E-18 |
| 7 | -0.247037 | -5.51369E-06 | 3.74904E-09 | -2.06537E-12 | 1.23146E-16 |
| 8 | -153904 | -9.85118E-07 | 8.87484E-10 | -3.41061E-13 | 4.76382E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 98.082 | mm | 0.392 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. The patent does not print its distance. It is calculated from the
  magnification.
- With this magnification the paraxial image lies 12.54 behind the last surface. The table ends at
  11.3. The magnification is printed with few digits, and the best focus of such a fast lens is not
  the paraxial one.
- The table was read by an AI from the text of the patent and traced before it was taken.
