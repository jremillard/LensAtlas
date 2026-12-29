# Projection television lens with plastic aspheres, 13.1 mm F/3, embodiment 12

- lens: US6476981B1/embodiment-12
- source: US6476981B1
- example: Embodiment 12, Tables 23, 24 and 35, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 13.1
- f_number: 3.0
- half_field_deg: 40.8
- magnification: -0.019881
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
| 1 | -841.9209 | 3.203478 | 1.489992/54.434 | asphere |
| 2 | -5231.554 | 1.095062 | air | asphere |
| 3 | 69.51901 | 2.734992 | 1.835000/42.980 |  |
| 4 | 20.32793 | 11.6905 | air |  |
| 5 | -43.21449 | 12.99298 | 1.740779/27.760 |  |
| 6 | -65.22959 | 0.2498337 | air |  |
| 7 | 53.61654 | 1.500052 | 1.720000/50.340 |  |
| 8 | 32.30624 | 14.56074 | air |  |
| 9 | 37.5226 | 12.9999 | 1.761820/26.550 |  |
| 10 | -331.5616 | 14.39014 | air |  |
| 11 | infinity | 10.73627 | air | stop |
| 12 | -21.70731 | 1.514359 | 1.755200/27.530 |  |
| 13 | 19.60065 | 4.571194 | 1.757000/47.710 |  |
| 14 | -52.34443 | 2.161839 | air |  |
| 15 | 28.50746 | 12.52248 | 1.691000/54.700 |  |
| 16 | -45.47605 | 1.647272 | air |  |
| 17 | 67.77147 | 1.494541 | 1.489992/54.434 | asphere |
| 18 | 387.8449 | 5 | air | asphere |
| 19 | infinity | 26 | 1.516800/64.200 |  |
| 20 | infinity | 3 | air |  |
| 21 | infinity | 2.74 | 1.471693/65.850 |  |
| 22 | infinity | 1.600438 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 83.51789 | 2.996011E-05 | -5.60335E-08 | 8.894339E-11 | -5.843887E-14 | -3.640388E-18 | 3.114481E-20 |
| 2 | -31.94053 | 2.445142E-05 | -6.103844E-08 | 1.027784E-10 | -7.754485E-14 | 7.95714E-18 | 1.208113E-20 |
| 17 | -31.27388 | 1.877552E-05 | -1.893499E-07 | -3.406045E-10 | 7.957195E-13 | -3.597344E-15 | 1.302733E-17 |
| 18 | -0.1752637 | 4.354253E-05 | -1.080345E-07 | -3.745958E-10 | 1.359597E-12 | -8.899236E-16 | -2.429771E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.1 | mm | 0.0524 | printed | Table 35 |
| magnification | magnification |  | -0.019881 |  | 0.0002 | printed | Table 35 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Without the prism and the cover glass and for a far screen, the calculated distance from surface
  18 to the focus is 28.34; Table 35 prints 28.31. The first lens has the focal length -2048.3
  (printed -2039.2) and the ninth lens 167.3 (printed 166.6). The printed focal lengths are about
  0.1 % shorter, as for green light instead of the yellow d line of the table.
- Surfaces 19 and 20 are the prism, 21 and 22 the cover glass of the panel. The table gives no
  distance behind surface 22; the last thickness is calculated.
- The F-number 3.0 is the effective one at the panel, so the numerical aperture there is 0.167.
- The table was read by an AI from the text of the patent and traced before it was taken.
