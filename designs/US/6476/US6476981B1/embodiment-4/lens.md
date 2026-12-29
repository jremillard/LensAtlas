# Projection television lens with plastic aspheres, 11.81 mm F/3, embodiment 4

- lens: US6476981B1/embodiment-4
- source: US6476981B1
- example: Embodiment 4, Tables 7, 8 and 33, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.81
- f_number: 3.0
- half_field_deg: 40.7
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
- Half field: 40.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -857.1902 | 4 | 1.491000/57.562 | asphere |
| 2 | 839.5905 | 0.3465107 | air | asphere |
| 3 | 39.5185 | 2.1 | 1.804000/46.600 |  |
| 4 | 21.66613 | 10.11072 | air |  |
| 5 | 519.9764 | 4.308265 | 1.712995/53.900 |  |
| 6 | 31.62875 | 13.59448 | air |  |
| 7 | 226.9871 | 16.99916 | 1.816000/46.600 |  |
| 8 | 657.5562 | 15.64538 | air |  |
| 9 | 35.46391 | 3 | 1.805180/25.460 |  |
| 10 | 428.4993 | 8.782068 | air |  |
| 11 | infinity | 14.91222 | air | stop |
| 12 | -22.46445 | 1.499389 | 1.846658/23.900 |  |
| 13 | 22.46445 | 6.6 | 1.804000/46.600 |  |
| 14 | -57.64896 | 2.022524 | air |  |
| 15 | 41.30102 | 8 | 1.804200/46.500 |  |
| 16 | -45.14387 | 0.3159966 | air |  |
| 17 | 79.84504 | 2.7 | 1.491000/57.562 | asphere |
| 18 | -159.4793 | 5.05 | air | asphere |
| 19 | infinity | 26 | 1.516800/64.200 |  |
| 20 | infinity | 3 | air |  |
| 21 | infinity | 2.74 | 1.471693/65.850 |  |
| 22 | infinity | 1.558623 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 61.47392 | 3.488096E-05 | -8.556207E-08 | 1.233159E-10 | -6.151001E-14 | -1.239872E-17 | 2.221955E-20 |
| 2 | -2.371598 | 3.8106E-05 | -1.308669E-07 | 2.38922E-10 | -1.636992E-13 | -1.300786E-18 | 3.143226E-20 |
| 17 | -86.91896 | 4.192842E-06 | -1.59226E-07 | -2.239349E-10 | 2.687869E-12 | -9.251255E-15 | 1.213119E-17 |
| 18 | -6.846372 | 5.081868E-06 | -6.216346E-08 | -5.053071E-10 | 3.187124E-12 | -8.53166E-15 | 8.608394E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.81 | mm | 0.0472 | printed | Table 33 |
| magnification | magnification |  | -0.01328 |  | 0.0002 | printed | Table 33 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Without the prism and the cover glass and for a far screen, the calculated distance from surface
  18 to the focus is 28.45; Table 33 prints 28.42. The first lens has the focal length -863.18
  (printed -860) and the ninth lens 108.8 (printed 108.3). The printed focal lengths are about 0.1 %
  shorter, as for green light instead of the yellow d line of the table.
- Surfaces 19 and 20 are the prism, 21 and 22 the cover glass of the panel. The table gives no
  distance behind surface 22; the last thickness is calculated.
- The F-number 3.0 is the effective one at the panel, so the numerical aperture there is 0.167.
- The table was read by an AI from the text of the patent and traced before it was taken.
