# Projection television lens with plastic aspheres, 11.8 mm F/3, embodiment 2

- lens: US6476981B1/embodiment-2
- source: US6476981B1
- example: Embodiment 2, Tables 3, 4 and 33, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.8
- f_number: 3.0
- half_field_deg: 40.7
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
- Half field: 40.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1710.84 | 4 | 1.491000/57.562 | asphere |
| 2 | 411.2035 | 0.2498413 | air | asphere |
| 3 | 36.60318 | 2.1 | 1.834807/42.700 |  |
| 4 | 19.94054 | 11.04508 | air |  |
| 5 | -604.3048 | 7.417911 | 1.651597/58.500 |  |
| 6 | 37.91543 | 11.40665 | air |  |
| 7 | 327.2071 | 16.99859 | 1.834807/42.700 |  |
| 8 | 6237.36 | 15.47037 | air |  |
| 9 | 30.04677 | 3 | 1.846659/23.800 |  |
| 10 | 109.3535 | 4.394806 | air |  |
| 11 | infinity | 16.47393 | air | stop |
| 12 | -22.77507 | 1.498516 | 1.846660/23.830 |  |
| 13 | 23.12486 | 5.2 | 1.816000/46.570 |  |
| 14 | -57.34652 | 2.15917 | air |  |
| 15 | 37.80682 | 8 | 1.788000/47.490 |  |
| 16 | -53.31699 | 0.2514563 | air |  |
| 17 | 69.65503 | 2.5 | 1.491000/57.562 | asphere |
| 18 | -130.9394 | 5 | air | asphere |
| 19 | infinity | 26 | 1.516800/64.200 |  |
| 20 | infinity | 3 | air |  |
| 21 | infinity | 2.74 | 1.471693/65.850 |  |
| 22 | infinity | 1.566919 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 99.7967 | 3.55812E-05 | -8.508987E-08 | 1.276517E-10 | -6.963811E-14 | -1.0259E-17 | 2.658208E-20 |
| 2 | -37.5129 | 3.79901E-05 | -1.277095E-07 | 2.387996E-10 | -1.694814E-13 | -1.924539E-18 | 3.56469E-20 |
| 17 | -63.68665 | 6.633412E-06 | -1.87145E-07 | -3.75579E-10 | 2.803074E-12 | -8.24862E-15 | 1.305476E-17 |
| 18 | 1.586652 | 8.736506E-06 | -8.916185E-08 | -6.724678E-10 | 3.50418E-12 | -7.944529E-15 | 8.905515E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.8 | mm | 0.0472 | printed | Table 33 |
| magnification | magnification |  | -0.017182 |  | 0.0002 | printed | Table 33 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Without the prism and the cover glass and for a far screen, the calculated distance from surface
  18 to the focus is 28.37; Table 33 prints 28.33. The first lens has the focal length -674.78
  (printed -672) and the ninth lens 92.98 (printed 92.6). The printed focal lengths are about 0.1 %
  shorter, as for green light instead of the yellow d line of the table.
- Surfaces 19 and 20 are the prism, 21 and 22 the cover glass of the panel. The table gives no
  distance behind surface 22; the last thickness is calculated.
- The F-number 3.0 is the effective one at the panel, so the numerical aperture there is 0.167.
- The table was read by an AI from the text of the patent and traced before it was taken.
