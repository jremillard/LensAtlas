# Projection television lens with plastic aspheres, 11.76 mm F/3, embodiment 16

- lens: US6476981B1/embodiment-16
- source: US6476981B1
- example: Embodiment 16, Tables 31, 32 and 35, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.76
- f_number: 3.0
- half_field_deg: 40.8
- magnification: -0.017241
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
| 1 | 6198.378 | 2.630708 | 1.489992/54.434 | asphere |
| 2 | 7925.966 | 0.3171195 | air | asphere |
| 3 | 39.00887 | 1.500182 | 1.816000/46.570 |  |
| 4 | 19.38906 | 10.63401 | air |  |
| 5 | 5126.807 | 4.541206 | 1.651597/58.500 |  |
| 6 | 33.02215 | 7.186782 | air |  |
| 7 | 192.5698 | 13.00034 | 1.788001/47.400 |  |
| 8 | 738.5878 | 22.37514 | air |  |
| 9 | 34.68041 | 2.526525 | 1.846659/23.800 |  |
| 10 | -2342.251 | 2.113203 | air |  |
| 11 | infinity | 15.71381 | air | stop |
| 12 | -25.94778 | 1.5 | 1.922864/21.300 |  |
| 13 | 23.27625 | 7.043356 | 1.815500/44.540 |  |
| 14 | -52.54686 | 3.637059 | air |  |
| 15 | 43.10476 | 5.674874 | 1.804000/46.600 |  |
| 16 | -44.91299 | 0.2495246 | air |  |
| 17 | 87.18978 | 1.495283 | 1.489992/54.434 | asphere |
| 18 | -2724.36 | 5 | air | asphere |
| 19 | infinity | 26 | 1.516800/64.200 |  |
| 20 | infinity | 3 | air |  |
| 21 | infinity | 2.74 | 1.471693/65.850 |  |
| 22 | infinity | 1.578671 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -30.30736 | 3.75768E-05 | -9.389944E-08 | 1.629011E-10 | -9.699929E-14 | -1.906152E-17 | 6.719206E-20 |
| 2 | 87.6773 | 3.57514E-05 | -1.198186E-07 | 2.42849E-10 | -1.843526E-13 | -4.851966E-19 | 3.878404E-20 |
| 17 | -98.28087 | 1.742825E-05 | -2.08411E-07 | -5.683136E-10 | 3.344891E-12 | -7.390991E-15 | 1.576511E-17 |
| 18 | -100 | 2.003811E-05 | -1.287568E-07 | -8.585787E-10 | 4.203414E-12 | -7.788488E-15 | 1.241846E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.76 | mm | 0.047 | printed | Table 35 |
| magnification | magnification |  | -0.017241 |  | 0.0002 | printed | Table 35 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table does not mark the stop. Surface 11 is a plane in air as in all other embodiments, where
  it is the stop.
- Without the prism and the cover glass and for a far screen, the calculated distance from surface
  18 to the focus is 28.38; Table 35 prints 28.34. The first lens has the focal length 58007
  (printed 57752) and the ninth lens 172.5 (printed 171.69). The printed focal lengths are about 0.1
  % shorter, as for green light instead of the yellow d line of the table.
- Surfaces 19 and 20 are the prism, 21 and 22 the cover glass of the panel. The table gives no
  distance behind surface 22; the last thickness is calculated.
- The F-number 3.0 is the effective one at the panel, so the numerical aperture there is 0.167.
- The table was read by an AI from the text of the patent and traced before it was taken.
