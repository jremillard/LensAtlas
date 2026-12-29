# Projection television lens with plastic aspheres, 11.74 mm F/3, embodiment 14

- lens: US6476981B1/embodiment-14
- source: US6476981B1
- example: Embodiment 14, Tables 27, 28 and 35, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.74
- f_number: 3.0
- half_field_deg: 40.8
- magnification: -0.017212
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

- Object at a distance of 658 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -603.1793 | 2.955373 | 1.489992/54.434 | asphere |
| 2 | -1252.088 | 1.387986 | air | asphere |
| 3 | 60.69826 | 1.726508 | 1.788000/47.490 |  |
| 4 | 18.98092 | 15.47505 | air |  |
| 5 | 227.6034 | 1.510625 | 1.539875/59.500 |  |
| 6 | 49.67085 | 0.9771814 | air |  |
| 7 | 63.10602 | 5.374711 | 1.757000/47.710 |  |
| 8 | 38.44805 | 15.32823 | air |  |
| 9 | 42.82509 | 13.00048 | 1.761820/26.610 |  |
| 10 | -114.9597 | 10.55714 | air |  |
| 11 | infinity | 12.39753 | air | stop |
| 12 | -21.24778 | 1.500236 | 1.805180/25.460 |  |
| 13 | 22.53205 | 4.233733 | 1.799349/42.200 |  |
| 14 | -48.86455 | 0.2497661 | air |  |
| 15 | 32.98936 | 10.18058 | 1.754870/52.300 |  |
| 16 | -33.90229 | 0.2819121 | air |  |
| 17 | 79.17403 | 1.495547 | 1.489992/54.434 | asphere |
| 18 | 225.3868 | 5 | air | asphere |
| 19 | infinity | 26 | 1.516800/64.200 |  |
| 20 | infinity | 3 | air |  |
| 21 | infinity | 2.74 | 1.471693/65.850 |  |
| 22 | infinity | 1.625134 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -26.16893 | 4.227432E-05 | -9.466499E-08 | 1.842539E-10 | -1.319885E-13 | -4.221653E-17 | 1.419174E-19 |
| 2 | -1.930807 | 3.871608E-05 | -1.018586E-07 | 2.019807E-10 | -1.701488E-13 | 2.01313E-17 | 1.637545E-20 |
| 17 | -68.23142 | 2.28362E-05 | -2.70887E-07 | -6.283583E-10 | 2.837882E-12 | -1.158778E-14 | 4.216551E-17 |
| 18 | -99.99808 | 4.451478E-05 | -1.447993E-07 | -9.556536E-10 | 3.473324E-12 | -4.533846E-15 | 1.169178E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.74 | mm | 0.047 | printed | Table 35 |
| magnification | magnification |  | -0.017212 |  | 0.0002 | printed | Table 35 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Without the prism and the cover glass and for a far screen, the calculated distance from surface
  18 to the focus is 28.43; Table 35 prints 28.38. The first lens has the focal length -2378.8
  (printed -2368.3) and the ninth lens 248.2 (printed 247.2). The printed focal lengths are about
  0.1 % shorter, as for green light instead of the yellow d line of the table.
- Surfaces 19 and 20 are the prism, 21 and 22 the cover glass of the panel. The table gives no
  distance behind surface 22; the last thickness is calculated.
- The F-number 3.0 is the effective one at the panel, so the numerical aperture there is 0.167.
- The table was read by an AI from the text of the patent and traced before it was taken.
