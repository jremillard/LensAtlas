# Projection television lens with plastic aspheres, 13.06 mm F/3, embodiment 11

- lens: US6476981B1/embodiment-11
- source: US6476981B1
- example: Embodiment 11, Tables 21, 22 and 35, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 13.06
- f_number: 3.0
- half_field_deg: 40.8
- magnification: -0.019685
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

- Object at a distance of 635 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1390.67 | 4.185881 | 1.489992/54.434 | asphere |
| 2 | 805.1359 | 0.2918614 | air | asphere |
| 3 | 62.0464 | 2.839725 | 1.788000/47.490 |  |
| 4 | 22.24512 | 19.59418 | air |  |
| 5 | -129.6011 | 12.99994 | 1.728250/28.320 |  |
| 6 | -699.6454 | 7.187816 | air |  |
| 7 | 84.56022 | 2.861461 | 1.713000/53.940 |  |
| 8 | 39.86477 | 26.90172 | air |  |
| 9 | 39.24201 | 1.500029 | 1.761820/26.610 |  |
| 10 | -205.7601 | 5.74705 | air |  |
| 11 | infinity | 18.18225 | air | stop |
| 12 | -26.56824 | 3.932377 | 1.846660/23.780 |  |
| 13 | 27.55332 | 5.010506 | 1.734000/51.050 |  |
| 14 | -52.04682 | 0.2502205 | air |  |
| 15 | 34.51878 | 13.00213 | 1.666720/48.300 |  |
| 16 | -46.2861 | 0.5637651 | air |  |
| 17 | 83.21754 | 1.492744 | 1.489992/54.434 | asphere |
| 18 | 201.1324 | 5 | air | asphere |
| 19 | infinity | 32.5 | 1.516800/64.200 |  |
| 20 | infinity | 3 | air |  |
| 21 | infinity | 2.75 | 1.471693/65.850 |  |
| 22 | infinity | 1.795323 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 93.10387 | 2.044687E-05 | -2.458899E-08 | 3.178228E-11 | -1.567616E-14 | -4.721763E-19 | 4.565291E-21 |
| 2 | 99.98684 | 1.834117E-05 | -2.535183E-08 | 3.541249E-11 | -2.374629E-14 | 6.133367E-19 | 3.367383E-21 |
| 17 | -32.15951 | 1.809774E-05 | -8.305159E-08 | -1.415711E-10 | 2.892582E-13 | -7.282812E-16 | -1.749714E-19 |
| 18 | -57.91904 | 3.210501E-05 | -5.833339E-08 | -1.429583E-10 | 3.49421E-13 | -3.386451E-16 | -2.418731E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.06 | mm | 0.0522 | printed | Table 35 |
| magnification | magnification |  | -0.019685 |  | 0.0002 | printed | Table 35 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Without the prism and the cover glass and for a far screen, the calculated distance from surface
  18 to the focus is 32.83; Table 35 prints 32.8. The first lens has the focal length -1040 (printed
  -1035.4) and the ninth lens 288.5 (printed 287.2). The printed focal lengths are about 0.1 %
  shorter, as for green light instead of the yellow d line of the table.
- Surfaces 19 and 20 are the prism, 21 and 22 the cover glass of the panel. The table gives no
  distance behind surface 22; the last thickness is calculated.
- The F-number 3.0 is the effective one at the panel, so the numerical aperture there is 0.167.
- The table was read by an AI from the text of the patent and traced before it was taken.
