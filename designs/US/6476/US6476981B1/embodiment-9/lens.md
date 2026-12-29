# Projection television lens with plastic aspheres, 13.1 mm F/3, embodiment 9

- lens: US6476981B1/embodiment-9
- source: US6476981B1
- example: Embodiment 9, Tables 17, 18 and 35, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 13.1
- f_number: 3.0
- half_field_deg: 40.8
- magnification: -0.019724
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

- Object at a distance of 637 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4494.27 | 4.650422 | 1.489992/54.434 | asphere |
| 2 | 1456.582 | 0.245643 | air | asphere |
| 3 | 71.2524 | 1.297247 | 1.696800/55.460 |  |
| 4 | 22.21056 | 10.53273 | air |  |
| 5 | 106.661 | 2.845912 | 1.612930/36.960 |  |
| 6 | 64.49724 | 1.563557 | air |  |
| 7 | 52.84431 | 2.664931 | 1.638540/55.450 |  |
| 8 | 25.63078 | 36.21167 | air |  |
| 9 | 45.55582 | 10.079 | 1.698950/30.050 |  |
| 10 | -98.05225 | 2.977628 | air |  |
| 11 | infinity | 20.33078 | air | stop |
| 12 | -28.83125 | 4.114032 | 1.784720/25.700 |  |
| 13 | 25.46096 | 8.342249 | 1.696800/55.460 |  |
| 14 | -61.86268 | 1.199754 | air |  |
| 15 | 37.6032 | 9.396622 | 1.638540/55.450 |  |
| 16 | -47.60497 | 0.2506909 | air |  |
| 17 | 66.75076 | 1.753369 | 1.489992/54.434 | asphere |
| 18 | 363.9572 | 5 | air | asphere |
| 19 | infinity | 32.5 | 1.516800/64.200 |  |
| 20 | infinity | 3 | air |  |
| 21 | infinity | 2.75 | 1.471693/65.850 |  |
| 22 | infinity | 1.760414 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -92.22774 | 1.971099E-05 | -2.475828E-08 | 2.896435E-11 | -1.109442E-14 | 3.375709E-19 | 1.911005E-21 |
| 2 | -7.69473 | 1.683886E-05 | -2.895817E-08 | 4.193713E-11 | -2.624312E-14 | 7.529653E-19 | 1.776388E-21 |
| 17 | -29.60278 | 2.255141E-05 | -8.83763E-08 | -1.650042E-10 | 4.092086E-13 | -1.785349E-17 | 7.020797E-20 |
| 18 | -63.02929 | 2.609136E-05 | -6.655522E-08 | -1.64352E-10 | 4.358646E-13 | -1.166587E-17 | -1.896072E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.1 | mm | 0.0524 | printed | Table 35 |
| magnification | magnification |  | -0.019724 |  | 0.0002 | printed | Table 35 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Without the prism and the cover glass and for a far screen, the calculated distance from surface
  18 to the focus is 32.80; Table 35 prints 32.75. The first lens has the focal length -4400.3
  (printed -4380.9) and the ninth lens 166.5 (printed 165.8). The printed focal lengths are about
  0.1 % shorter, as for green light instead of the yellow d line of the table.
- Surfaces 19 and 20 are the prism, 21 and 22 the cover glass of the panel. The table gives no
  distance behind surface 22; the last thickness is calculated.
- The F-number 3.0 is the effective one at the panel, so the numerical aperture there is 0.167.
- The table was read by an AI from the text of the patent and traced before it was taken.
