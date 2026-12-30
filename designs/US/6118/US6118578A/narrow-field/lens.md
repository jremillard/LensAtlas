# Infrared telescope, narrow field, 5 elements, 7 times

- lens: US6118578A/narrow-field
- source: US6118578A
- example: Table ONE, narrow field of view
- type: infrared telescope
- elements: 5
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- half_field_deg: 1.8
- wavelength_um: 10
- reading: AI

## Description

A telescope for a heat camera of 8 to 10 micrometers, by the US Army. It uses gallium arsenide and
zinc sulfide instead of germanium, which becomes opaque when it is hot. Three more lenses can be
swung in to change to a wide field.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 10 µm. The patent names the materials only.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent gives the lengths in centimeters. They are multiplied by 10 here.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter 140.
- Half field: 1.8 degrees.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 296.66724 | 12 | 3.2778 | gallium arsenide, asphere |
| 2 | 645.168 | 106.93 | air |  |
| 3 | 80.431 | 12.478 | 3.2778 | gallium arsenide |
| 4 | 122.74035 | 0.721 | air | asphere |
| 5 | 74.72747 | 4 | 2.2002 | zinc sulfide, asphere |
| 6 | 46.266 | 67.22 | air |  |
| 7 | -30 | 4 | 2.2002 | zinc sulfide, asphere |
| 8 | 101.79 | 1.228 | air |  |
| 9 | 685.653 | 11.053 | 3.2778 | gallium arsenide |
| 10 | -30 | 25 | air | asphere |
| 11 | infinity | 10 | air | stop |

Materials are indexes at 10 µm: 3.2778 for gallium arsenide and 2.2002 for zinc sulfide.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.4517E-09 | 8.20696E-14 | -2.57532E-17 | 4.09212E-22 |
| 4 | 0 | -2.072E-08 | 2.79387E-12 | -1.89034E-14 | 7.89119E-18 |
| 5 | 0 | -2.53978E-07 | -5.25269E-11 | -5.36648E-14 | 2.99429E-17 |
| 7 | 0 | 3.84896E-05 | 6.79456E-08 | -1.0445E-09 | 7.69781E-12 |
| 10 | 0 | 5.08406E-06 | 9.41133E-09 | -3.88707E-11 | 1.19099E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | angular magnification | small angles | -7.0041 |  | 0.035020375 | printed | table 4: EFL divided by 4.0, the focal length of the test lens |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Angular magnification: the patent puts an ideal lens behind the telescope and prints the focal
  length of the whole. Its own focal length is 40 mm: an exit pupil of 20 mm and F/2.0. The table
  then gives 7.0041 times. The traced value is 7.0045, and the light leaves parallel at the axis.
- The text says that the lengths are in inches. Table 8 repeats the same numbers in centimeters, and
  the pupil of 14 also fits centimeters.
- Not all rows of the table show the second surface's space: the space between lenses 15 and 16,
  0.1228, is printed only for the wide field and is used for both. It fits.
- The stop is the exit pupil behind the telescope, 20 mm wide. The last thickness, 10 mm, only gives
  the drawing an end.
- Table 3 prints the aspheric terms in the order A, B, C, D for the powers 4, 6, 8 and 10.
- Table 3 prints 4.08406E-03 for the first term of A(5), the back of the last lens, and 5.08406E-03
  for the same surface in the wide field, A(13). The second is right: with it the light leaves
  parallel within 0.1 mrad over the whole front lens, with the first only within 8.6 mrad.
- The table was read by an AI from the text of the patent and traced before it was taken.
