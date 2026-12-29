# Projection television lens with plastic aspheres, 13.1 mm F/3, embodiment 10

- lens: US6476981B1/embodiment-10
- source: US6476981B1
- example: Embodiment 10, Tables 19, 20 and 35, in text.md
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

- Object at a distance of 635 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2317.91 | 4.061196 | 1.489992/54.434 | asphere |
| 2 | -7685.313 | 0.7536351 | air | asphere |
| 3 | 72.50679 | 1.298605 | 1.696800/55.460 |  |
| 4 | 22.72697 | 11.74987 | air |  |
| 5 | -252.8271 | 11.66906 | 1.612930/36.960 |  |
| 6 | 577.1316 | 2.551327 | air |  |
| 7 | 59.3177 | 1.299789 | 1.638540/55.450 |  |
| 8 | 27.64018 | 36.12846 | air |  |
| 9 | 42.35997 | 13.00024 | 1.698950/30.050 |  |
| 10 | -117.676 | 1.640229 | air |  |
| 11 | infinity | 20.71258 | air | stop |
| 12 | -28.87555 | 2.810199 | 1.784720/25.700 |  |
| 13 | 25.23108 | 7.411813 | 1.696800/55.460 |  |
| 14 | -61.88349 | 2.11826 | air |  |
| 15 | 36.03857 | 11.61748 | 1.638540/55.450 |  |
| 16 | -50.65724 | 0.2496512 | air |  |
| 17 | 72.67479 | 1.303835 | 1.489992/54.434 | asphere |
| 18 | 384.2801 | 5 | air | asphere |
| 19 | infinity | 32.5 | 1.516800/64.200 |  |
| 20 | infinity | 3 | air |  |
| 21 | infinity | 2.75 | 1.471693/65.850 |  |
| 22 | infinity | 1.791905 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 99.89908 | 1.928159E-05 | -2.423915E-08 | 2.869503E-11 | -1.222559E-14 | -2.652584E-19 | 3.001476E-21 |
| 2 | -79.41187 | 1.687649E-05 | -2.943213E-08 | 4.16205E-11 | -2.641613E-14 | 9.629678E-19 | 3.470043E-21 |
| 17 | -32.94878 | 2.168022E-05 | -8.96807E-08 | -1.661546E-10 | 4.029354E-13 | -3.612867E-17 | 2.230396E-19 |
| 18 | 99.95861 | 2.640798E-05 | -6.685668E-08 | -1.659298E-10 | 4.341009E-13 | -3.596126E-17 | -2.461449E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.1 | mm | 0.0524 | printed | Table 35 |
| magnification | magnification |  | -0.019724 |  | 0.0002 | printed | Table 35 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Without the prism and the cover glass and for a far screen, the calculated distance from surface
  18 to the focus is 32.83; Table 35 prints 32.79. The first lens has the focal length -6775.1
  (printed -6745.2) and the ninth lens 182.7 (printed 181.9). The printed focal lengths are about
  0.1 % shorter, as for green light instead of the yellow d line of the table.
- Surfaces 19 and 20 are the prism, 21 and 22 the cover glass of the panel. The table gives no
  distance behind surface 22; the last thickness is calculated.
- The F-number 3.0 is the effective one at the panel, so the numerical aperture there is 0.167.
- The table was read by an AI from the text of the patent and traced before it was taken.
