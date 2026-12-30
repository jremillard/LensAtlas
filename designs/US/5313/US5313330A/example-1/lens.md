# Zoom projector lens 97 to 187 mm, F/6, with plastic aspheres, for a flat display

- lens: US5313330A/example-1
- source: US5313330A
- example: Example 1, TABLE 1
- type: zoom projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- f_number: 6
- half_field_deg: 26.0
- wavelength_um: 0.54607
- reading: AI

## Description

A zoom lens for a projector that throws the picture of a flat display (a liquid crystal panel) onto
a screen. It has two groups, one that spreads the light and one that focuses it. The zoom changes
the space between them and the distance to the display. The stop is not a diaphragm in the lens. The
lamp optics decide where the light passes. By U.S. Precision Lens, from the patent "Zoom projection
lens systems".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 16, diameter 46.
- Aperture: 46 mm diameter at the stop.
- Half field: see the table.
- Image: surface 17, plane.

| position | object distance | d7 | d13 | half field (deg) |
|---|---|---|---|---|
| 1 | 2820 | 105.3189 | 10.185 | 26 |
| 2 | 2830 | 7 | 108.5023 | 14.2 |
| 3 | infinity | 42.2847 | 49.4623 | 18.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 147.7706 | 8.3 | 1.49354 / 57.3 | L1, acrylic, asphere |
| 3 | 47.949 | 48 | air |  |
| 4 | -116.576 | 5 | 1.49354 / 57.3 | L2, acrylic, asphere |
| 5 | 6789.2319 | 0.33552 | air | asphere |
| 6 | 254.8877 | 11.09166 | 1.7343 / 28.2 | L3, SF10 |
| 7 | -726.3653 | d7 | air |  |
| 8 | 104.6865 | 24 | 1.49354 / 57.3 | L4, acrylic, asphere |
| 9 | -132.295 | 26.74812 | air |  |
| 10 | -131.2653 | 8.6 | 1.7343 / 28.2 | L5, SF10 |
| 11 | 135.7989 | 0.9 | air |  |
| 12 | 251.3018 | 29.12239 | 1.49354 / 57.3 | L6, acrylic, asphere |
| 13 | -60.0909 | d13 | air |  |
| 14 | infinity | 5 | 1.52458 / 59.2 | L7, K5 |
| 15 | infinity | -100 | air |  |
| 16 | infinity | 274.98691 | air |  |
| 17 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.4939E-07 | -7.5779E-12 | 6.3058E-15 | -7.5592E-18 | 3.2205E-21 | -2.4317E-25 |
| 4 | -1 | -4.0243E-07 | 2.6883E-10 | 9.3864E-14 | -6.0836E-17 | -6.1237E-20 | -4.4125E-23 |
| 5 | 0 | -4.2811E-07 | 2.2767E-10 | -1.811E-14 | -3.0029E-17 | -4.1024E-20 | -4.5638E-23 |
| 8 | 0 | -3.8878E-07 | -7.3047E-11 | -6.4535E-14 | 4.1473E-17 | 2.1631E-20 | -3.9818E-23 |
| 12 | 0 | -4.8791E-07 | 2.326E-10 | -3.1838E-13 | 1.5959E-16 | 6.3956E-19 | -7.1293E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 96.661 | mm | 0.387 | printed | TABLE 1 |
| f_2 | focal length | position 2 | 186.871 | mm | 0.747 | printed | TABLE 1 |
| f_3 | focal length | position 3 | 139.986 | mm | 0.56 | printed | TABLE 1 |

## Printed but not compared

- Clear diameters, Q-values and the places of the moving "operative" stop (TABLE 9): see
  [text.md](../text.md).

## Notes

- The object is the screen.
- The patent does not print the distance of the screen. The printed thicknesses put the picture
  of positions 1 and 2 before the printed place if the screen is far away. The distances were
  calculated so that the light meets at the printed place. Both come out near 2.8 m, and the rays
  then meet within about 0.01 mm. Position 3 is sharp for a very far screen.
- The stop is the pupil of the lamp optics. The patent calls it a pseudo-aperture stop. It lies 100
  mm in front of surface 15, so that thickness is negative.
- The half field of position 1 is half of the printed total angle of 52 degrees. The other half
  fields are calculated for the same size of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
