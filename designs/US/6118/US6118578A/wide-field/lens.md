# Infrared telescope, wide field, 8 elements, 1.86 times

- lens: US6118578A/wide-field
- source: US6118578A
- example: Table TWO, wide field of view
- type: infrared telescope
- elements: 8
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- half_field_deg: 3.3
- wavelength_um: 10
- reading: AI

## Description

A telescope for a heat camera of 8 to 10 micrometers, by the US Army. It uses gallium arsenide and
zinc sulfide instead of germanium, which becomes opaque when it is hot. Three lenses have been swung
in between the front lens and the rest to change from 7 to 1.9 times.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 10 µm. The patent names the materials only.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent gives the lengths in centimeters. They are multiplied by 10 here.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter 37.4.
- Half field: 3.3 degrees.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 296.66724 | 12 | 3.2778 | gallium arsenide, asphere |
| 2 | 645.168 | 10 | air |  |
| 3 | -91.061 | 3.298 | 3.2778 | gallium arsenide |
| 4 | -513.3971 | 10.862 | air | asphere |
| 5 | -52.253 | 4 | 2.2002 | zinc sulfide |
| 6 | -51.1403 | 67.602 | air | asphere |
| 7 | 212.945 | 7.067 | 3.2778 | gallium arsenide |
| 8 | -677.4494 | 4.1 | air | asphere |
| 9 | 80.431 | 12.478 | 3.2778 | gallium arsenide |
| 10 | 122.74035 | 0.721 | air | asphere |
| 11 | 74.72747 | 4 | 2.2002 | zinc sulfide, asphere |
| 12 | 46.266 | 67.22 | air |  |
| 13 | -30 | 4 | 2.2002 | zinc sulfide, asphere |
| 14 | 101.79 | 1.228 | air |  |
| 15 | 685.653 | 11.053 | 3.2778 | gallium arsenide |
| 16 | -30 | 25 | air | asphere |
| 17 | infinity | 10 | air | stop |

Materials are indexes at 10 µm: 3.2778 for gallium arsenide and 2.2002 for zinc sulfide.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.3417E-09 | 8.20696E-14 | -2.57532E-17 | 4.09212E-22 |
| 4 | 0 | -1.13353E-07 | -3.76078E-10 | -7.94363E-13 | 9.6876E-16 |
| 6 | 0 | 1.76906E-07 | -6.26166E-12 | 4.09053E-13 | 6.90652E-16 |
| 8 | 0 | 9.13334E-08 | 2.43422E-12 | -2.65317E-15 | 5.18144E-19 |
| 10 | 0 | -2.072E-08 | 2.79387E-12 | -1.89034E-14 | 7.89119E-18 |
| 11 | 0 | -2.53978E-07 | -5.25269E-11 | -5.36658E-14 | 2.99429E-17 |
| 13 | 0 | 3.84896E-05 | 6.79456E-08 | -1.0446E-09 | 7.69781E-12 |
| 16 | 0 | 5.08406E-06 | 9.41133E-09 | -3.88707E-11 | 1.19099E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | angular magnification | small angles | -1.8643 |  | 0.0093215 | printed | table 5: EFL divided by 4.0, the focal length of the test lens |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Angular magnification: the patent puts an ideal lens behind the telescope and prints the focal
  length of the whole. Its own focal length is 40 mm: an exit pupil of 20 mm and F/2.0. The table
  then gives 1.8643 times. The traced value is 1.8679, and the light leaves parallel within 0.03
  mrad for a ray 1 cm off the axis.
- The text says that the lengths are in inches. Table 8 repeats the same numbers in centimeters, and
  the pupil of 14 also fits centimeters.
- The picture inside, plane 14, lies 5.1399 cm behind lens 13 and is not given as a surface.
- The stop is the exit pupil behind the telescope, 20 mm wide. The last thickness, 10 mm, only gives
  the drawing an end.
- Table 3 prints the aspheric terms in the order A, B, C, D for the powers 4, 6, 8 and 10.
- Table 3 prints -4.45170E-06 for the first term of the front lens in the narrow field, A(1), and
  -3.34170E-06 in the wide field, A(6), although it is the same lens. In the narrow field only the
  first value works. In the wide field the light uses so little of the lens that both work, and the
  printed one is kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
