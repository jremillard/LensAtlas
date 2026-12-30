# Projection zoom lens, 5 elements, 79.289 to 120 mm, f/4.8 to 5.9

- lens: US5278698A/embodiment-21
- source: US5278698A
- example: Embodiment 21 (Tables 36 to 38) in text.md
- type: projection zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 79.289 to 120
- f_number: 4.8 to 5.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Magnifying projecting
lens". It has 5 elements and 2 aspheric surfaces. The focal length is 79.289 to 120 mm at f/4.8 to
5.9. The table gives 4 positions.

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

| position | focal length | object distance | F-number | d4 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 80 | inf | 4.8 | 82.73 | 164.88 | 10.04779 |
| 2 | 120 | inf | 5.9 | 39.97 | 206.24 | 10.04203 |
| 3 | 79.289 | 4610.03 | 4.8 | 85.35 | 164.88 | 10.0769 |
| 4 | 118.45 | 1694.33 | 5.9 | 46.96 | 206.24 | 10.0939 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.809 | 3 | 1.713 / 53.8 | element 1 |
| 2 | -1075.258 | 7 | air |  |
| 3 | -43.782 | 7.81 | 1.80518 / 25.4 | element 2 |
| 4 | -37.344 | d4 | air |  |
| 5 | 97.327 | 2.5 | 1.80518 / 25.4 | element 3 |
| 6 | 39.36 | 9 | 1.7 / 48.1 | element 4 |
| 7 | -164.662 | d7 | air |  |
| 8 | 64.447 | 7 | 1.49176 / 57.4 | element 5, asphere |
| 9 | infinity | d9 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | -20.210812 | 4.5398975E-06 | -2.2885244E-09 |
| 9 | 0 | 6.796929E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.32 | printed | Embodiment 21 (Tables 36 to 38) in text.md |
| f_2 | focal length | position 2 | 120 | mm | 0.48 | printed | Embodiment 21 (Tables 36 to 38) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last lens is an aspheric plastic condenser close to the picture that is projected. It stands
  still.
- The patent prints dc = 10.04 for the distance of the picture from the last surface. The calculated
  distances at all four positions agree within 0.05 mm.
- The printed magnifications are -0.017 in position 3 and -0.067 in position 4. The object distances
  are calculated from them.
- The patent prints the power of ten of A4 of the first condenser surface as 10^5; it is 10^-5, as
  the other examples show.
- The asphere table names the condenser surfaces "eleventh" and "twelfth", as in embodiment 20. Here
  they are surfaces 8 and 9.
- The table was read by an AI from the text of the patent and traced before it was taken.
