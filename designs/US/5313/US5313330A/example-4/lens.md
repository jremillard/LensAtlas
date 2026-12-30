# Zoom projector lens 100 to 200 mm, F/4.7, with plastic aspheres, for a flat display

- lens: US5313330A/example-4
- source: US5313330A
- example: Example 4, TABLE 4
- type: zoom projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- f_number: 4.7
- half_field_deg: 26.0
- wavelength_um: 0.54607
- reading: AI

## Description

A zoom lens for a projector that throws the picture of a flat display (a liquid crystal panel) onto
a screen. It has two groups and all its lenses are plastic. The stop is not a diaphragm in the lens.
The lamp optics decide where the light passes. By U.S. Precision Lens, from the patent "Zoom
projection lens systems".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16, diameter 58.
- Aperture: 58 mm diameter at the stop.
- Half field: see the table.
- Image: surface 17, plane.

| position | d7 | d13 | half field (deg) |
|---|---|---|---|
| 1 | 93.7356 | 4.3519 | 26 |
| 2 | 1.3292 | 96.7583 | 13.7 |
| 3 | 40.9319 | 41.2436 | 19.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | air |  |
| 2 | 129.749 | 14.5 | 1.59495 / 30.7 | L1, polystyrene, asphere |
| 3 | 1639.067 | 0.15436 | air | asphere |
| 4 | -657.8899 | 5 | 1.49354 / 57.3 | L2, acrylic, asphere |
| 5 | 60.8125 | 61.11412 | air |  |
| 6 | -54.2323 | 8.3 | 1.49354 / 57.3 | L3, acrylic |
| 7 | -79.2724 | d7 | air | asphere |
| 8 | 88.6338 | 22.36147 | 1.49354 / 57.3 | L4, acrylic, asphere |
| 9 | -165.1153 | 18.59682 | air |  |
| 10 | -98.9888 | 9 | 1.59495 / 30.7 | L5, polystyrene |
| 11 | 138.3304 | 8.11547 | air | asphere |
| 12 | 146.5779 | 24.77029 | 1.49354 / 57.3 | L6, acrylic, asphere |
| 13 | -73.4081 | d13 | air | asphere |
| 14 | infinity | 5 | 1.52458 / 59.2 | L7, K5 |
| 15 | infinity | -100 | air |  |
| 16 | infinity | 275.00021 | air |  |
| 17 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1 | 8.3552E-08 | -5.7211E-12 | -4.7404E-16 | 6.1784E-19 | 5.4553E-23 | -4.9177E-26 |
| 3 | -12 | 5.9179E-08 | 2.9478E-11 | 2.3708E-15 | -3.2984E-19 | -9.8003E-23 | -7.0219E-29 |
| 4 | 0 | 3.5589E-07 | 1.667E-11 | 1.0435E-15 | 3.105E-19 | -5.7773E-23 | 4.27E-26 |
| 7 | 0 | -1.9572E-07 | -6.8472E-11 | 9.873E-18 | -7.6654E-18 | -1.8888E-21 | 1.1968E-24 |
| 8 | 0 | -2.0992E-07 | -3.5773E-11 | -1.674E-14 | 3.0802E-20 | 1.0427E-21 | -2.0784E-25 |
| 11 | -1 | 1.9869E-08 | -1.2166E-10 | -3.7602E-14 | -7.4682E-18 | -7.1816E-22 | 3.3144E-25 |
| 12 | 0 | -2.805E-07 | -1.861E-11 | -6.1007E-15 | -3.0983E-18 | -5.5898E-22 | 6.5688E-26 |
| 13 | -1 | -7.2624E-08 | 1.6029E-11 | 7.8577E-15 | 3.89E-18 | 1.4224E-21 | 4.1318E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 99.9999 | mm | 0.4 | printed | TABLE 4 |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | TABLE 4 |
| f_3 | focal length | position 3 | 140 | mm | 0.56 | printed | TABLE 4 |

## Printed but not compared

- Clear diameters, Q-values and the places of the moving "operative" stop (TABLE 9): see
  [text.md](../text.md).

## Notes

- The stop is the pupil of the lamp optics. The patent calls it a pseudo-aperture stop. It lies 100
  mm in front of surface 15, so that thickness is negative.
- The half field of position 1 is half of the printed total angle of 52 degrees. The other half
  fields are calculated for the same size of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
