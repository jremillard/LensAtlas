# Projection television lens with plastic aspheres, 13.09 mm F/3, embodiment 13

- lens: US6476981B1/embodiment-13
- source: US6476981B1
- example: Embodiment 13, Tables 25, 26 and 35, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 13.09
- f_number: 3.0
- half_field_deg: 40.8
- magnification: -0.019841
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
| 1 | -599.2092 | 2.676792 | 1.489992/54.434 | asphere |
| 2 | 1391.308 | 1.257861 | air | asphere |
| 3 | 66.66451 | 2.647799 | 1.816000/46.570 |  |
| 4 | 21.26742 | 19.55055 | air |  |
| 5 | -35.03642 | 13.00301 | 1.784460/25.700 |  |
| 6 | -47.82944 | 0.6216297 | air |  |
| 7 | 41.01784 | 2.029422 | 1.743065/49.300 |  |
| 8 | 30.87222 | 17.37111 | air |  |
| 9 | 37.60808 | 5.001567 | 1.740770/27.760 |  |
| 10 | -1593.841 | 11.22675 | air |  |
| 11 | infinity | 14.70783 | air | stop |
| 12 | -24.7878 | 1.500387 | 1.805180/25.460 |  |
| 13 | 26.28332 | 4.117082 | 1.787854/47.400 |  |
| 14 | -56.46642 | 0.3882194 | air |  |
| 15 | 34.20678 | 12.38591 | 1.755000/52.320 |  |
| 16 | -40.88545 | 0.5457473 | air |  |
| 17 | 86.75544 | 1.495717 | 1.489992/54.434 | asphere |
| 18 | 186.7659 | 5 | air | asphere |
| 19 | infinity | 26 | 1.516800/64.200 |  |
| 20 | infinity | 3 | air |  |
| 21 | infinity | 2.74 | 1.471693/65.850 |  |
| 22 | infinity | 1.598574 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 100.0001 | 3.248251E-05 | -6.08689E-08 | 8.837601E-11 | -5.15408E-14 | -1.035071E-17 | 3.153386E-20 |
| 2 | 44.0595 | 2.743487E-05 | -6.547972E-08 | 9.606841E-11 | -6.205737E-14 | 6.565884E-18 | 5.537783E-21 |
| 17 | -65.98609 | 1.411972E-05 | -1.725094E-07 | -2.775721E-10 | 1.083998E-12 | -3.542026E-15 | 1.19586E-17 |
| 18 | -41.30937 | 3.367615E-05 | -9.468725E-08 | -4.292242E-10 | 1.30916E-12 | -9.331098E-16 | 7.748371E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.09 | mm | 0.0524 | printed | Table 35 |
| magnification | magnification |  | -0.019841 |  | 0.0002 | printed | Table 35 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Without the prism and the cover glass and for a far screen, the calculated distance from surface
  18 to the focus is 28.34; Table 35 prints 28.3. The first lens has the focal length -854.39
  (printed -850.6) and the ninth lens 329 (printed 327.6). The printed focal lengths are about 0.1 %
  shorter, as for green light instead of the yellow d line of the table.
- Surfaces 19 and 20 are the prism, 21 and 22 the cover glass of the panel. The table gives no
  distance behind surface 22; the last thickness is calculated.
- The F-number 3.0 is the effective one at the panel, so the numerical aperture there is 0.167.
- The table was read by an AI from the text of the patent and traced before it was taken.
