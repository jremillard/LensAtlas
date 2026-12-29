# Projection television lens with plastic aspheres, 11.74 mm F/3, embodiment 1

- lens: US6476981B1/embodiment-1
- source: US6476981B1
- example: Embodiment 1, Tables 1, 2 and 33, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.74
- f_number: 3.0
- half_field_deg: 40.9
- magnification: -0.017182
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
- Half field: 40.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1711.618 | 3.147535 | 1.489992/54.434 | asphere |
| 2 | 1553.54 | 0.2690544 | air | asphere |
| 3 | 38.58173 | 1.500396 | 1.804200/46.500 |  |
| 4 | 19.3963 | 11.15668 | air |  |
| 5 | -187.8675 | 3.871242 | 1.639999/60.100 |  |
| 6 | 37.25129 | 13.8697 | air |  |
| 7 | 263.9815 | 13.00113 | 1.804000/46.600 |  |
| 8 | -326.625 | 22.6207 | air |  |
| 9 | 33.12989 | 2.819631 | 1.805177/25.400 |  |
| 10 | 480.4245 | 2.788473 | air |  |
| 11 | infinity | 16.41939 | air | stop |
| 12 | -27.81725 | 1.538833 | 1.922860/20.880 |  |
| 13 | 21.99634 | 7.294133 | 1.799516/42.200 |  |
| 14 | -53.39774 | 3.8731 | air |  |
| 15 | 42.75749 | 5.381131 | 1.799516/42.200 |  |
| 16 | -51.95336 | 0.2497059 | air |  |
| 17 | 85.09905 | 1.494431 | 1.489992/54.434 | asphere |
| 18 | -1041.653 | 5 | air | asphere |
| 19 | infinity | 26 | 1.516800/64.200 |  |
| 20 | infinity | 3 | air |  |
| 21 | infinity | 2.74 | 1.471693/65.850 |  |
| 22 | infinity | 1.570455 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -97.93349 | 3.794564E-05 | -9.418119E-08 | 1.419512E-10 | -7.244458E-14 | -1.664242E-17 | 4.158138E-20 |
| 2 | 100.0007 | 3.809485E-05 | -1.332728E-07 | 2.485224E-10 | -1.759275E-13 | -2.03323E-19 | 3.416992E-20 |
| 17 | -99.66243 | 1.159277E-05 | -1.912386E-07 | -5.113205E-10 | 3.327714E-12 | -8.378437E-15 | 1.259487E-17 |
| 18 | -26.54997 | 8.451771E-06 | -1.043664E-07 | -8.103108E-10 | 3.984874E-12 | -7.928243E-15 | 8.637377E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.74 | mm | 0.047 | printed | Table 33 |
| magnification | magnification |  | -0.017182 |  | 0.0002 | printed | Table 33 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Without the prism and the cover glass and for a far screen, the calculated distance from surface
  18 to the focus is 28.37; Table 33 prints 28.34. The first lens has the focal length -34556
  (printed -34404) and the ninth lens 160.6 (printed 159.9). The printed focal lengths are about 0.1
  % shorter, as for green light instead of the yellow d line of the table.
- Surfaces 19 and 20 are the prism, 21 and 22 the cover glass of the panel. The table gives no
  distance behind surface 22; the last thickness is calculated.
- The F-number 3.0 is the effective one at the panel, so the numerical aperture there is 0.167.
- The table was read by an AI from the text of the patent and traced before it was taken.
