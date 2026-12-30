# Zoom projector lens 350 to 700 mm, F/4.5, with plastic aspheres, for a flat display

- lens: US5313330A/example-6
- source: US5313330A
- example: Example 6, TABLE 6
- type: zoom projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- f_number: 4.5
- half_field_deg: 17.5
- wavelength_um: 0.54607
- reading: AI

## Description

A zoom lens for a projector that throws the picture of a flat display (a liquid crystal panel) onto
a screen. It has three groups: one stays in its place near the screen, and the two others move. The
stop is not a diaphragm in the lens. The lamp optics decide where the light passes. By U.S.
Precision Lens, from the patent "Zoom projection lens systems".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20, diameter 110.
- Aperture: 110 mm diameter at the stop.
- Half field: see the table.
- Image: surface 21, plane.

| position | d5 | d11 | d19 | half field (deg) |
|---|---|---|---|---|
| 1 | 8.5645 | 204.7524 | -149.3006 | 17.5 |
| 2 | 64.4775 | 0.2 | -0.6612 | 9 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 15 | air |  |
| 2 | 1284.4359 | 14 | 1.58482 / 40.6 | L1, LF5 |
| 3 | 169.8491 | 24.41682 | air |  |
| 4 | 212.1903 | 34 | 1.51872 / 64 | L2, BK7 |
| 5 | -286.4625 | d5 | air |  |
| 6 | -208.7216 | 9 | 1.49354 / 57.3 | L3, acrylic |
| 7 | 669.6813 | 0.2 | air | asphere |
| 8 | 439.5682 | 11 | 1.49354 / 57.3 | L4, acrylic |
| 9 | 125.8011 | 6.58892 | air |  |
| 10 | 144.1627 | 14 | 1.76859 / 26.3 | L5, SF14 |
| 11 | 260.0031 | d11 | air |  |
| 12 | 153.0303 | 24 | 1.49354 / 57.3 | L6, acrylic |
| 13 | 903.3169 | 0.2 | air | asphere |
| 14 | 218.9853 | 25.89357 | 1.51872 / 64 | L7, BK7 |
| 15 | -342.6197 | 3.08925 | air |  |
| 16 | -260.5514 | 14 | 1.81265 / 25.2 | L8, SF6 |
| 17 | -2867.9861 | 88.59519 | air |  |
| 18 | -371.4034 | 15 | 1.49354 / 57.3 | L9, acrylic, asphere |
| 19 | -1102.947 | d19 | air |  |
| 20 | infinity | 489.9855 | air |  |
| 21 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 7 | 0 | -3.4433E-08 | -1.795E-12 | 3.6124E-16 | -1.1122E-19 | 1.3025E-23 | -5.2557E-28 |
| 13 | 0 | -1.5099E-08 | -1.5738E-12 | -1.0528E-16 | -5.2941E-21 | -3.1255E-25 | -1.6262E-29 |
| 18 | 0 | -1.3605E-07 | -9.4245E-12 | 7.0024E-16 | -3.0411E-19 | 2.0568E-23 | -1.3422E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 349.995 | mm | 1.4 | printed | TABLE 6 |
| f_2 | focal length | position 2 | 699.981 | mm | 2.8 | printed | TABLE 6 |

## Printed but not compared

- Clear diameters, Q-values and the places of the moving "operative" stop (TABLE 9): see
  [text.md](../text.md).

## Notes

- The table prints A10 of surface 13 as -5.2941E-25. This is a misprint for -5.2941E-21, the value
  used here. As printed, the picture of position 2 is blurred by about 2 mm. With the changed
  exponent it is sharp to 0.03 mm, also at the edge of the field, and no other single change does
  that.
- The stop is the pupil of the lamp optics. The patent calls it a pseudo-aperture stop. It lies
  0.66122 mm in front of surface 19, so that thickness is negative.
- The half field of position 1 is half of the printed total angle of 35 degrees. The other half
  fields are calculated for the same size of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
