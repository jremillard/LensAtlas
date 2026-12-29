# Projection television lens with plastic aspheres, 11.77 mm F/3, embodiment 7

- lens: US6476981B1/embodiment-7
- source: US6476981B1
- example: Embodiment 7, Tables 13, 14 and 33, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.77
- f_number: 3.0
- half_field_deg: 40.8
- magnification: -0.013263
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
| 1 | -523.6556 | 4 | 1.491000/57.562 | asphere |
| 2 | 514.0728 | 0.25 | air | asphere |
| 3 | 37.515 | 2.1 | 1.804000/46.600 |  |
| 4 | 21.736 | 10.77 | air |  |
| 5 | 2217.9 | 3.14 | 1.712995/53.900 |  |
| 6 | 35.336 | 18.25 | air |  |
| 7 | 313.31 | 17 | 1.816000/46.600 |  |
| 8 | 1904.3 | 15.56 | air |  |
| 9 | 33.114 | 3 | 1.805180/25.460 |  |
| 10 | 201.15 | 8.02 | air |  |
| 11 | infinity | 15.18 | air | stop |
| 12 | -22.032 | 1.5 | 1.846658/23.900 |  |
| 13 | 22.032 | 6.6 | 1.804000/46.600 |  |
| 14 | -62.301 | 2.16 | air |  |
| 15 | 41.22 | 8 | 1.804200/46.500 |  |
| 16 | -45.149 | 0.25 | air |  |
| 17 | 83.18422 | 3.34 | 1.491000/57.562 | asphere |
| 18 | -137.8496 | 5.03 | air | asphere |
| 19 | infinity | 26 | 1.516800/64.200 |  |
| 20 | infinity | 3 | air |  |
| 21 | infinity | 2.74 | 1.471693/65.850 |  |
| 22 | infinity | 1.549556 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 32.79982 | 3.502097E-05 | -8.659474E-08 | 1.254221E-10 | -6.621484E-14 | -1.05832E-17 | 2.183465E-20 |
| 2 | -3.143952 | 3.812891E-05 | -1.303601E-07 | 2.349004E-10 | -1.595244E-13 | -2.334303E-18 | 3.338646E-20 |
| 17 | -96.65446 | 1.881046E-06 | -1.372124E-07 | -1.411683E-10 | 2.626272E-12 | -9.930887E-15 | 1.444762E-17 |
| 18 | -2.165457 | 3.451288E-06 | -3.241644E-08 | -4.953759E-10 | 3.387749E-12 | -9.61484E-15 | 1.106609E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.77 | mm | 0.0471 | printed | Table 33 |
| magnification | magnification |  | -0.013263 |  | 0.0002 | printed | Table 33 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Without the prism and the cover glass and for a far screen, the calculated distance from surface
  18 to the focus is 28.43; Table 33 prints 28.39. The first lens has the focal length -527.66
  (printed -526) and the ninth lens 106.2 (printed 105.8). The printed focal lengths are about 0.1 %
  shorter, as for green light instead of the yellow d line of the table.
- Surfaces 19 and 20 are the prism, 21 and 22 the cover glass of the panel. The table gives no
  distance behind surface 22; the last thickness is calculated.
- The F-number 3.0 is the effective one at the panel, so the numerical aperture there is 0.167.
- The table was read by an AI from the text of the patent and traced before it was taken.
