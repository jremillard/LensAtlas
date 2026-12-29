# Projection television lens with plastic aspheres, 11.76 mm F/3, embodiment 6

- lens: US6476981B1/embodiment-6
- source: US6476981B1
- example: Embodiment 6, Tables 11, 12 and 33, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.76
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
| 1 | -509.144 | 4 | 1.491000/57.562 | asphere |
| 2 | 501.634 | 0.2498593 | air | asphere |
| 3 | 37.54287 | 2.1 | 1.804000/46.600 |  |
| 4 | 21.76233 | 10.76568 | air |  |
| 5 | 2231.883 | 3.135127 | 1.712995/53.900 |  |
| 6 | 35.37868 | 18.25084 | air |  |
| 7 | 313.367 | 17.00064 | 1.816000/46.600 |  |
| 8 | 1909.378 | 15.55713 | air |  |
| 9 | 33.12202 | 3 | 1.805180/25.460 |  |
| 10 | 201.5731 | 8.016883 | air |  |
| 11 | infinity | 15.17681 | air | stop |
| 12 | -22.02969 | 1.499535 | 1.846658/23.900 |  |
| 13 | 22.02969 | 6.6 | 1.804000/46.600 |  |
| 14 | -62.34574 | 2.161838 | air |  |
| 15 | 41.2278 | 8 | 1.804200/46.500 |  |
| 16 | -45.19019 | 0.2527504 | air |  |
| 17 | 83.1779 | 3.280524 | 1.491000/57.562 | asphere |
| 18 | -136.2782 | 5.05 | air | asphere |
| 19 | infinity | 26 | 1.516800/64.200 |  |
| 20 | infinity | 3 | air |  |
| 21 | infinity | 2.74 | 1.471693/65.850 |  |
| 22 | infinity | 1.553551 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 35.99297 | 3.550727E-05 | -8.608519E-08 | 1.234223E-10 | -6.299764E-14 | -1.204586E-17 | 2.133438E-20 |
| 2 | -16.67316 | 3.890915E-05 | -1.305022E-07 | 2.352367E-10 | -1.601313E-13 | -2.449284E-18 | 3.279995E-20 |
| 17 | -96.396 | 2.032791E-06 | -1.338339E-07 | -1.477365E-10 | 2.661889E-12 | -9.91988E-15 | 1.195667E-17 |
| 18 | -4.653719 | 3.755977E-06 | -3.333157E-08 | -4.677662E-10 | 3.349598E-12 | -9.915828E-15 | 9.690964E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.76 | mm | 0.047 | printed | Table 33 |
| magnification | magnification |  | -0.013263 |  | 0.0002 | printed | Table 33 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Without the prism and the cover glass and for a far screen, the calculated distance from surface
  18 to the focus is 28.45; Table 33 prints 28.42. The first lens has the focal length -513.95
  (printed -512) and the ninth lens 105.7 (printed 105.3). The printed focal lengths are about 0.1 %
  shorter, as for green light instead of the yellow d line of the table.
- Surfaces 19 and 20 are the prism, 21 and 22 the cover glass of the panel. The table gives no
  distance behind surface 22; the last thickness is calculated.
- The F-number 3.0 is the effective one at the panel, so the numerical aperture there is 0.167.
- The table was read by an AI from the text of the patent and traced before it was taken.
