# Projection zoom lens, 6 elements, 79.348 to 120 mm, f/4.8 to 5.8

- lens: US5278698A/embodiment-20
- source: US5278698A
- example: Embodiment 20 (Tables 33 to 35) in text.md
- type: projection zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 79.348 to 120
- f_number: 4.8 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Magnifying projecting
lens". It has 6 elements and 2 aspheric surfaces. The focal length is 79.348 to 120 mm at f/4.8 to
5.8. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 80 | inf | 4.8 | 90.97 | 159.79 | 9.990954 |
| 2 | 120 | inf | 5.8 | 44.53 | 204.78 | 9.975369 |
| 3 | 79.348 | 4612.76 | 4.8 | 93.47 | 159.79 | 10.02213 |
| 4 | 118.39 | 1697.11 | 5.8 | 51.21 | 204.78 | 10.02713 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.085 | 3 | 1.7 / 48.1 | element 1 |
| 2 | 1582.532 | 10.6 | air |  |
| 3 | -46.654 | 6.38 | 1.72825 / 28.5 | element 2 |
| 4 | -36.406 | d4 | air |  |
| 5 | 66.399 | 5 | 1.7 / 48.1 | element 3 |
| 6 | 297.93 | 16.86 | air |  |
| 7 | 94.614 | 2.5 | 1.80518 / 25.4 | element 4 |
| 8 | 42.787 | 8 | air |  |
| 9 | 54.653 | 9 | 1.51633 / 64.1 | element 5 |
| 10 | -330.606 | d10 | air |  |
| 11 | 74.31 | 6 | 1.49176 / 57.4 | element 6, asphere |
| 12 | infinity | d12 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | -37.212671 | 4.2603526E-06 | -2.1429823E-09 |
| 12 | 0 | 6.796929E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.32 | printed | Embodiment 20 (Tables 33 to 35) in text.md |
| f_2 | focal length | position 2 | 120 | mm | 0.48 | printed | Embodiment 20 (Tables 33 to 35) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last lens is an aspheric plastic condenser close to the picture that is projected. It stands
  still.
- The patent prints dc = 10.0 for the distance of the picture from the last surface. The calculated
  distances at all four positions agree within 0.05 mm.
- The printed magnifications are -0.017 in position 3 and -0.067 in position 4. The object distances
  are calculated from them.
- The patent prints the power of ten of A4 of the first condenser surface as 10^5; it is 10^-5, as
  the other examples show.
- The table was read by an AI from the text of the patent and traced before it was taken.
