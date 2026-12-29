# Projection television lens with plastic aspheres, 11.79 mm F/3, embodiment 5

- lens: US6476981B1/embodiment-5
- source: US6476981B1
- example: Embodiment 5, Tables 9, 10 and 33, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.79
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
| 1 | -601.8854 | 4 | 1.491000/57.562 | asphere |
| 2 | 520.4573 | 0.2703166 | air | asphere |
| 3 | 40.02822 | 2.1 | 1.804000/46.600 |  |
| 4 | 22.41336 | 10.15046 | air |  |
| 5 | 498.9752 | 5.784902 | 1.712995/53.900 |  |
| 6 | 32.25873 | 14.10595 | air |  |
| 7 | 264.9808 | 16.99993 | 1.816000/46.600 |  |
| 8 | 698.9414 | 15.89897 | air |  |
| 9 | 36.24176 | 3 | 1.805180/25.460 |  |
| 10 | 543.6698 | 8.3939 | air |  |
| 11 | infinity | 15.38992 | air | stop |
| 12 | -22.58841 | 1.544061 | 1.846658/23.900 |  |
| 13 | 22.58841 | 6.6 | 1.804000/46.600 |  |
| 14 | -59.80308 | 1.892749 | air |  |
| 15 | 41.59889 | 8 | 1.804200/46.500 |  |
| 16 | -43.25921 | 0.4108565 | air |  |
| 17 | 83.96508 | 3 | 1.491000/57.562 | asphere |
| 18 | -180.2816 | 5.05 | air | asphere |
| 19 | infinity | 26 | 1.516800/64.200 |  |
| 20 | infinity | 3 | air |  |
| 21 | infinity | 2.74 | 1.471693/65.850 |  |
| 22 | infinity | 1.562694 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 37.07323 | 3.466149E-05 | -8.559092E-08 | 1.234039E-10 | -6.162899E-14 | -1.299142E-17 | 2.139878E-20 |
| 2 | -4.342745 | 3.812919E-05 | -1.315087E-07 | 2.409289E-10 | -1.647443E-13 | -1.138081E-18 | 3.171298E-20 |
| 17 | -98.6391 | 4.194747E-06 | -1.523829E-07 | -2.141446E-10 | 2.682498E-12 | -9.288939E-15 | 1.209083E-17 |
| 18 | -5.714724 | 6.472698E-06 | -5.681415E-08 | -5.013798E-10 | 3.27029E-12 | -8.951631E-15 | 9.159071E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.79 | mm | 0.0472 | printed | Table 33 |
| magnification | magnification |  | -0.01328 |  | 0.0002 | printed | Table 33 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Without the prism and the cover glass and for a far screen, the calculated distance from surface
  18 to the focus is 28.46; Table 33 prints 28.42. The first lens has the focal length -567.78
  (printed -565) and the ninth lens 117.1 (printed 116.6). The printed focal lengths are about 0.1 %
  shorter, as for green light instead of the yellow d line of the table.
- Surfaces 19 and 20 are the prism, 21 and 22 the cover glass of the panel. The table gives no
  distance behind surface 22; the last thickness is calculated.
- The F-number 3.0 is the effective one at the panel, so the numerical aperture there is 0.167.
- The table was read by an AI from the text of the patent and traced before it was taken.
