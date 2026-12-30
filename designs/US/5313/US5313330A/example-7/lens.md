# Zoom projector lens 127 to 255 mm, F/6.3, with plastic aspheres, for a flat display

- lens: US5313330A/example-7
- source: US5313330A
- example: Example 7, TABLE 7
- type: zoom projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- f_number: 6.3
- half_field_deg: 21.0
- wavelength_um: 0.54607
- reading: AI

## Description

A zoom lens for a projector that throws the picture of a flat display (a liquid crystal panel) onto
a screen. It has four groups. The largest, next to the display, stays in its place, and the other
three move. The stop is not a diaphragm in the lens. The lamp optics decide where the light passes.
By U.S. Precision Lens, from the patent "Zoom projection lens systems".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 6.3 (all positions).
- Half field: see the table.
- Image: surface 15, plane.

| position | d1 | d3 | d6 | d8 | half field (deg) |
|---|---|---|---|---|---|
| 1 | -80.9854 | 2.2378 | 113.9058 | 54.5465 | 21 |
| 2 | -27.4886 | 87.819 | 0.7132 | 30 | 10.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air |  |
| 2 | 235.6873 | 9.508 | 1.48914 / 70.2 | L1, FK5 |
| 3 | -433.4475 | d3 | air |  |
| 4 | -810.588 | 2 | 1.64128 / 55.2 | L2, SK18 |
| 5 | 63.9254 | 4.4699 | 1.81265 / 25.2 | L3, SK6 |
| 6 | 87.303 | d6 | air |  |
| 7 | 69.5601 | 6.2922 | 1.59495 / 30.7 | L4, polystyrene |
| 8 | 112.1866 | d8 | air | asphere |
| 9 | -42.0495 | 4 | 1.81265 / 25.2 | L5, SF6 |
| 10 | -261.2156 | 0.295 | air |  |
| 11 | -645.2294 | 27.1426 | 1.49354 / 57.3 | L6, acrylic, asphere |
| 12 | -56.4311 | 0.19456 | air | asphere |
| 13 | 243.9553 | 59.21634 | 1.49354 / 57.3 | L7, acrylic, asphere |
| 14 | -90.5093 | 240.15401 | air |  |
| 15 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 8 | 0 | -5.0583E-07 | 2.9906E-10 | -1.7018E-13 | -1.885E-16 | -3.9E-20 | 1.643E-22 |
| 11 | 0 | 9.5975E-09 | -1.0386E-11 | -5.21E-15 | -1.0665E-18 | 4.132E-22 | 6.12E-25 |
| 12 | 0 | 2.3299E-07 | 8.3416E-11 | 3.2125E-15 | 4.2519E-18 | 2.3713E-21 | 8.5905E-25 |
| 13 | 0 | -2.5822E-07 | -9.1341E-12 | -9.2901E-16 | 2.8111E-19 | 2.3E-22 | -5.5377E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 127.001 | mm | 0.508 | printed | TABLE 7 |
| f_2 | focal length | position 2 | 254.985 | mm | 1.02 | printed | TABLE 7 |

## Printed but not compared

- Clear diameters, Q-values and the places of the moving "operative" stop (TABLE 9): see
  [text.md](../text.md).

## Notes

- The table prints the glass of lens L3 as SK6, which is not in the glass table of the patent. It is
  SF6: with its index both focal lengths and the place of the picture agree to 0.01 mm, with SK6
  they are 5 % off.
- Surface 1 is the pupil of the lamp optics, which lies in front of the lens for light from the
  screen. Its thicknesses are negative because it lies inside the lens. The light leaves the display
  straight ahead (telecentric).
- The half field of position 1 is half of the printed total angle of 42 degrees. The other half
  fields are calculated for the same size of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
