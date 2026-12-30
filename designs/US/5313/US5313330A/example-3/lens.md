# Zoom projector lens 97 to 187 mm, F/4.7, with plastic aspheres, for a flat display

- lens: US5313330A/example-3
- source: US5313330A
- example: Example 3, TABLE 3
- type: zoom projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- f_number: 4.7
- half_field_deg: 26.0
- wavelength_um: 0.54607
- reading: AI

## Description

A zoom lens for a projector that throws the picture of a flat display (a liquid crystal panel) onto
a screen. It has two groups. One lens of the second group is made of glass. The stop is not a
diaphragm in the lens. The lamp optics decide where the light passes. By U.S. Precision Lens, from
the patent "Zoom projection lens systems".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 18, diameter 58.
- Aperture: 58 mm diameter at the stop.
- Half field: see the table.
- Image: surface 19, plane.

| position | object distance | d7 | d15 | half field (deg) |
|---|---|---|---|---|
| 1 | 2970 | 102.3759 | 1.1197 | 26 |
| 2 | 2910 | 7 | 96.4956 | 14.2 |
| 3 | infinity | 41.2284 | 39.076 | 18.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.11596 | air |  |
| 2 | 132.1436 | 8.3 | 1.49354 / 57.3 | L1, acrylic, asphere |
| 3 | 57.8077 | 49.07854 | air |  |
| 4 | -83.7485 | 5 | 1.49354 / 57.3 | L2, acrylic, asphere |
| 5 | 772.3318 | 0.33552 | air | asphere |
| 6 | 206.9599 | 11.09166 | 1.7343 / 28.2 | L3, SF10 |
| 7 | -924.9597 | d7 | air |  |
| 8 | 95.0301 | 21.5 | 1.49354 / 57.3 | L4, acrylic, asphere |
| 9 | -248.3701 | 30.78008 | air |  |
| 10 | -88.5629 | 8.6 | 1.7343 / 28.2 | L5, SF10 |
| 11 | 338.0039 | 0.3 | air |  |
| 12 | 212.3057 | 29.2026 | 1.64128 / 55.2 | L6, SK18 |
| 13 | -83.6662 | 0.3 | air |  |
| 14 | 3349.2141 | 9.5 | 1.49354 / 57.3 | L7, acrylic, asphere |
| 15 | -747.2829 | d15 | air |  |
| 16 | infinity | 5 | 1.52458 / 59.2 | L8, K5 |
| 17 | infinity | -100 | air |  |
| 18 | infinity | 274.9989 | air |  |
| 19 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.9965E-07 | 2.8973E-11 | 1.3936E-14 | -8.9923E-18 | 2.9474E-21 | -1.1117E-25 |
| 4 | -1 | -6.887E-07 | 8.041E-11 | 4.2015E-14 | -4.7154E-17 | -3.2149E-21 | 1.5225E-24 |
| 5 | 0 | -3.5344E-07 | 2.0136E-10 | -3.6244E-14 | -4.3459E-18 | -3.7854E-21 | 1.2806E-24 |
| 8 | 0 | -1.2643E-07 | -9.5958E-12 | -3.1636E-15 | 5.7683E-18 | -3.2113E-21 | 2.2571E-25 |
| 14 | 0 | -3.8316E-07 | -3.6409E-11 | -1.2259E-14 | -1.4381E-18 | 2.2317E-21 | -7.5346E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 96.6657 | mm | 0.387 | printed | TABLE 3 |
| f_2 | focal length | position 2 | 186.898 | mm | 0.748 | printed | TABLE 3 |
| f_3 | focal length | position 3 | 139.999 | mm | 0.56 | printed | TABLE 3 |

## Printed but not compared

- Clear diameters, Q-values and the places of the moving "operative" stop (TABLE 9): see
  [text.md](../text.md).

## Notes

- The object is the screen.
- The patent does not print the distance of the screen. The printed thicknesses put the picture
  of positions 1 and 2 before the printed place if the screen is far away. The distances were
  calculated so that the light meets at the printed place. Both come out near 2.9 m, and the rays
  then meet within about 0.01 mm. Position 3 is sharp for a very far screen.
- The stop is the pupil of the lamp optics. The patent calls it a pseudo-aperture stop. It lies 100
  mm in front of surface 17, so that thickness is negative.
- The half field of position 1 is half of the printed total angle of 52 degrees. The other half
  fields are calculated for the same size of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
