# Zoom projector lens 172 to 332 mm, F/4.5, with plastic aspheres, for a flat display

- lens: US5313330A/example-5
- source: US5313330A
- example: Example 5, TABLE 5
- type: zoom projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- f_number: 4.5
- half_field_deg: 32.25
- wavelength_um: 0.54607
- reading: AI

## Description

A zoom lens for a projector that throws the picture of a flat display (a liquid crystal panel) onto
a screen. It has two groups and a wide field of 64.5 degrees. The stop is not a diaphragm in the
lens. The lamp optics decide where the light passes. By U.S. Precision Lens, from the patent "Zoom
projection lens systems".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 18, diameter 112.
- Aperture: 112 mm diameter at the stop.
- Half field: see the table.
- Image: surface 19, plane.

| position | object distance | d7 | d15 | half field (deg) |
|---|---|---|---|---|
| 1 | 4840 | 187.5544 | 2.3927 | 32.2 |
| 2 | 4980 | 9 | 175.5812 | 18.2 |
| 3 | 5460 | 73.2518 | 83.8534 | 23.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 35 | air |  |
| 2 | 291.6506 | 14.691 | 1.49354 / 57.3 | L1, acrylic, asphere |
| 3 | 91.5528 | 85.1 | air |  |
| 4 | -252.9235 | 8.85 | 1.49354 / 57.3 | L2, acrylic, asphere |
| 5 | 1880.2089 | 0.2 | air |  |
| 6 | 201.3033 | 12 | 1.79179 / 25.9 | L3, SF56 |
| 7 | 394.1693 | d7 | air |  |
| 8 | 195.0503 | 19 | 1.49354 / 57.3 | L4, acrylic, asphere |
| 9 | -535.02 | 72.85547 | air |  |
| 10 | -123.0726 | 12 | 1.67764 / 32 | L5, SF5 |
| 11 | 386.471 | 0.46806 | air |  |
| 12 | 359.6228 | 28 | 1.52458 / 59.2 | L6, K5 |
| 13 | -155.1373 | 0.43917 | air |  |
| 14 | -653.2521 | 21.75465 | 1.49354 / 57.3 | L7, acrylic, asphere |
| 15 | -127.7701 | d15 | air |  |
| 16 | infinity | 1.5 | 1.52458 / 59.2 | L8, K5 |
| 17 | infinity | -145 | air |  |
| 18 | infinity | 499.7688 | air |  |
| 19 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 6.8242E-08 | -1.355E-13 | 2.6193E-17 | 3.6012E-21 | 4.3287E-26 | -1.9037E-29 |
| 4 | 0 | -2.7254E-08 | 7.8741E-13 | 4.8712E-16 | -1.9468E-20 | -6.6543E-24 | 1.2531E-27 |
| 8 | 0 | -2.2833E-08 | -2.0492E-12 | 2.9533E-16 | 1.022E-19 | -7.2719E-23 | 9.9432E-27 |
| 14 | 0 | -6.6254E-08 | -3.7817E-13 | 8.2025E-17 | -3.4893E-20 | -1.2778E-23 | 3.067E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 172.289 | mm | 0.689 | printed | TABLE 5 |
| f_2 | focal length | position 2 | 331.534 | mm | 1.33 | printed | TABLE 5 |
| f_3 | focal length | position 3 | 248.787 | mm | 0.995 | printed | TABLE 5 |

## Printed but not compared

- Clear diameters, Q-values and the places of the moving "operative" stop (TABLE 9): see
  [text.md](../text.md).

## Notes

- The object is the screen.
- The patent does not print the distance of the screen. The printed thicknesses put the picture
  before the printed place if the screen is far away. The distances were calculated so that the
  light meets at the printed place. All three come out near 5 m.
- The row of surface 8 in the table of aspheres has lost its surface number. It is the only surface
  that fits: the other examples have an asphere there, and the light is sharp with it. SF5 is not in
  the glass table of the patent (which lists SF10 twice). Its index at the e line, 1.67764, is that
  of the Schott catalog.
- The stop is the pupil of the lamp optics. The patent calls it a pseudo-aperture stop. It lies 145
  mm in front of surface 17, so that thickness is negative.
- The half field of position 1 is half of the printed total angle of 64.5 degrees. The other half
  fields are calculated for the same size of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
