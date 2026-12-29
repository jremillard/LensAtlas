# Projection television lens with plastic aspheres, 11.76 mm F/3, embodiment 15

- lens: US6476981B1/embodiment-15
- source: US6476981B1
- example: Embodiment 15, Tables 29, 30 and 35, in text.md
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
| 1 | 15247.92 | 2.694712 | 1.489992/54.434 | asphere |
| 2 | 5848.48 | 0.2497689 | air | asphere |
| 3 | 34.74974 | 1.504101 | 1.834807/42.700 |  |
| 4 | 18.92363 | 9.93905 | air |  |
| 5 | -801.5277 | 3.479532 | 1.651597/58.500 |  |
| 6 | 31.99432 | 9.869403 | air |  |
| 7 | 282.4274 | 13.00055 | 1.816000/46.600 |  |
| 8 | -1313.844 | 22.70748 | air |  |
| 9 | 29.96767 | 1.500667 | 1.808095/22.800 |  |
| 10 | 347.0915 | 0.7294937 | air |  |
| 11 | infinity | 16.36707 | air | stop |
| 12 | -26.88375 | 1.739384 | 1.922860/20.880 |  |
| 13 | 22.01737 | 6.057039 | 1.799516/42.200 |  |
| 14 | -50.75866 | 4.457914 | air |  |
| 15 | 40.41164 | 5.506336 | 1.788000/47.490 |  |
| 16 | -50.29862 | 0.2504059 | air |  |
| 17 | 82.25537 | 1.496328 | 1.489992/54.434 | asphere |
| 18 | -3550.295 | 5 | air | asphere |
| 19 | infinity | 26 | 1.516800/64.200 |  |
| 20 | infinity | 3 | air |  |
| 21 | infinity | 2.74 | 1.471693/65.850 |  |
| 22 | infinity | 1.579896 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 47.73011 | 3.745201E-05 | -9.428939E-08 | 1.603991E-10 | -9.534442E-14 | -1.690193E-17 | 6.275441E-20 |
| 2 | 46.64074 | 3.551608E-05 | -1.21375E-07 | 2.432507E-10 | -1.82963E-13 | -4.737799E-19 | 3.942747E-20 |
| 17 | -86.71127 | 1.665085E-05 | -2.138813E-07 | -5.521734E-10 | 3.391058E-12 | -7.559908E-15 | 1.603144E-17 |
| 18 | -100.0012 | 1.78566E-05 | -1.324628E-07 | -8.530855E-10 | 4.248764E-12 | -7.870512E-15 | 1.240947E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.76 | mm | 0.047 | printed | Table 35 |
| magnification | magnification |  | -0.017241 |  | 0.0002 | printed | Table 35 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Without the prism and the cover glass and for a far screen, the calculated distance from surface
  18 to the focus is 28.38; Table 35 prints 28.35. The first lens has the focal length -19364
  (printed -19279) and the ninth lens 164.1 (printed 163.37). The printed focal lengths are about
  0.1 % shorter, as for green light instead of the yellow d line of the table.
- Surfaces 19 and 20 are the prism, 21 and 22 the cover glass of the panel. The table gives no
  distance behind surface 22; the last thickness is calculated.
- The F-number 3.0 is the effective one at the panel, so the numerical aperture there is 0.167.
- The table was read by an AI from the text of the patent and traced before it was taken.
