# Zoom projector lens 97 to 187 mm, F/6.6, with plastic aspheres, for a flat display

- lens: US5313330A/example-2
- source: US5313330A
- example: Example 2, TABLE 2
- type: zoom projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- f_number: 6.6
- half_field_deg: 26.0
- wavelength_um: 0.54607
- reading: AI

## Description

A zoom lens for a projector that throws the picture of a flat display (a liquid crystal panel) onto
a screen. It has two groups like example 1, with one more plastic lens next to the display. The stop
is not a diaphragm in the lens. The lamp optics decide where the light passes. By U.S. Precision
Lens, from the patent "Zoom projection lens systems".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 18, diameter 50.
- Aperture: 50 mm diameter at the stop.
- Half field: see the table.
- Image: surface 19, plane.

| position | object distance | d7 | d15 | half field (deg) |
|---|---|---|---|---|
| 1 | 2500 | 106.6248 | 0.1786 | 26 |
| 2 | 2910 | 7.8222 | 98.9813 | 14.2 |
| 3 | infinity | 43.2807 | 40.3244 | 18.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.69681 | air |  |
| 2 | 100 | 8.3 | 1.49354 / 57.3 | L1, acrylic, asphere |
| 3 | 42.8438 | 28.57154 | air |  |
| 4 | -110.0461 | 5 | 1.49354 / 57.3 | L2, acrylic, asphere |
| 5 | 629.1417 | 0.53389 | air |  |
| 6 | 82.9746 | 11.09166 | 1.79179 / 25.9 | L3, SF56 |
| 7 | 154.6644 | d7 | air |  |
| 8 | 143.5025 | 21.5 | 1.49354 / 57.3 | L4, acrylic, asphere |
| 9 | 1314.553 | 28.69805 | air |  |
| 10 | -83.7371 | 8.6 | 1.7231 / 29.3 | L5, SF1 |
| 11 | 277.7317 | 0.3 | air |  |
| 12 | 142.3509 | 22.30458 | 1.49354 / 57.3 | L6, acrylic |
| 13 | -65.7208 | 0.3 | air |  |
| 14 | 722.7241 | 9.5 | 1.49354 / 57.3 | L7, acrylic, asphere |
| 15 | -149.5103 | d15 | air |  |
| 16 | infinity | 5 | 1.52458 / 59.2 | L8, K5 |
| 17 | infinity | -100 | air |  |
| 18 | infinity | 324.991 | air |  |
| 19 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 5.7724E-07 | 7.3907E-11 | 5.2397E-14 | -2.2704E-17 | 1.0569E-21 | 3.2716E-24 |
| 4 | -1 | -4.4325E-07 | -2.7693E-10 | 2.583E-13 | -9.2185E-17 | -4.4867E-20 | 1.7037E-23 |
| 8 | 0 | -3.84E-07 | -4.1832E-11 | -3.9682E-14 | -4.3311E-17 | -1.2823E-20 | 2.5134E-23 |
| 14 | 0 | -2.919E-07 | -3.9975E-11 | -1.2051E-14 | -5.6163E-18 | 5.8932E-21 | -3.3636E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 96.6628 | mm | 0.387 | printed | TABLE 2 |
| f_2 | focal length | position 2 | 186.889 | mm | 0.748 | printed | TABLE 2 |
| f_3 | focal length | position 3 | 139.993 | mm | 0.56 | printed | TABLE 2 |

## Printed but not compared

- Clear diameters, Q-values and the places of the moving "operative" stop (TABLE 9): see
  [text.md](../text.md).

## Notes

- The object is the screen.
- The patent does not print the distance of the screen. The printed thicknesses put the picture
  of positions 1 and 2 before the printed place if the screen is far away. The distances were
  calculated so that the light meets at the printed place. Both come out near 2.5 to 2.9 m, and the
  rays then meet within about 0.01 mm. Position 3 is sharp for a very far screen.
- The stop is the pupil of the lamp optics. The patent calls it a pseudo-aperture stop. It lies 100
  mm in front of surface 17, so that thickness is negative.
- The half field of position 1 is half of the printed total angle of 52 degrees. The other half
  fields are calculated for the same size of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
