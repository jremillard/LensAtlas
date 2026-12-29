# Projection television lens with plastic aspheres, 11.76 mm F/3, embodiment 3

- lens: US6476981B1/embodiment-3
- source: US6476981B1
- example: Embodiment 3, Tables 5, 6 and 33, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.76
- f_number: 3.0
- half_field_deg: 40.8
- magnification: -0.01328
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a rear projection television with one or three small liquid crystal or mirror panels, by
Mitsubishi Electric. It has a very wide angle, so the set can be thin. The first and the last lens
are plastic and aspheric but have almost no power, so heat does not move the focus. There is room
for a prism between the lens and the panel, and the light hits the panel straight on.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 858.55 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -983.365 | 4 | 1.491000/57.562 | asphere |
| 2 | 653.741 | 0.2499424 | air | asphere |
| 3 | 36.94893 | 2.1 | 1.834807/42.700 |  |
| 4 | 19.97813 | 11.22461 | air |  |
| 5 | -475.8158 | 7.07271 | 1.651597/58.500 |  |
| 6 | 38.10695 | 12.69479 | air |  |
| 7 | 303.8669 | 17.00057 | 1.834807/42.700 |  |
| 8 | 20125.23 | 15.03549 | air |  |
| 9 | 29.67926 | 3 | 1.846659/23.800 |  |
| 10 | 103.5221 | 4.459065 | air |  |
| 11 | infinity | 16.34328 | air | stop |
| 12 | -22.87292 | 1.499737 | 1.846660/23.830 |  |
| 13 | 22.57837 | 5.2 | 1.816000/46.570 |  |
| 14 | -60.01505 | 2.294606 | air |  |
| 15 | 37.30937 | 8 | 1.788000/47.490 |  |
| 16 | -54.73622 | 0.2497811 | air |  |
| 17 | 68.30609 | 2.5 | 1.491000/57.562 | asphere |
| 18 | -124.9488 | 4.937 | air | asphere |
| 19 | infinity | 26 | 1.516800/64.200 |  |
| 20 | infinity | 3 | air |  |
| 21 | infinity | 2.74 | 1.471693/65.850 |  |
| 22 | infinity | 1.562915 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -74.16547 | 3.579802E-05 | -8.620212E-08 | 1.261877E-10 | -6.618258E-14 | -1.028724E-17 | 2.355187E-20 |
| 2 | -34.29799 | 3.838772E-05 | -1.30604E-07 | 2.414667E-10 | -1.70069E-13 | -2.008478E-18 | 3.566405E-20 |
| 17 | -60.25486 | 5.558487E-06 | -1.878464E-07 | -3.556067E-10 | 2.650949E-12 | -7.783328E-15 | 1.282689E-17 |
| 18 | 1.516725 | 7.666106E-06 | -8.713579E-08 | -6.730022E-10 | 3.496107E-12 | -8.021339E-15 | 9.377634E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.76 | mm | 0.047 | printed | Table 33 |
| magnification | magnification |  | -0.01328 |  | 0.0002 | printed | Table 33 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Without the prism and the cover glass and for a far screen, the calculated distance from surface
  18 to the focus is 28.35; Table 33 prints 28.31. The first lens has the focal length -799.12
  (printed -796) and the ninth lens 90.33 (printed 90). The printed focal lengths are about 0.1 %
  shorter, as for green light instead of the yellow d line of the table.
- Surfaces 19 and 20 are the prism, 21 and 22 the cover glass of the panel. The table gives no
  distance behind surface 22; the last thickness is calculated.
- The F-number 3.0 is the effective one at the panel, so the numerical aperture there is 0.167.
- The table was read by an AI from the text of the patent and traced before it was taken.
