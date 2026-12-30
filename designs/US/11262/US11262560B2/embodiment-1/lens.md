# Infrared lens with four plastic lenses, 4 elements, 2.08 mm, f/1.11

- lens: US11262560B2/embodiment-1
- source: US11262560B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.08
- f_number: 1.11
- half_field_deg: 37.65
- wavelength_um: 0.85
- reading: AI

## Description

An infrared lens with four plastic lenses from the patent "Four-piece infrared single wavelength
lens system having specified relative focal lengths" by NEWMAX TECHNOLOGY CO., LTD.. It has 4 lens
elements. It works with one color of invisible light and is fast, as needed for cameras that measure
distance or recognize faces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength in the infrared, see the notes. The printed index
  and Abbe number at the d line (587.6 nm) are in the remarks.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.155 | air |  |
| 2 | infinity | -0.155 | air | stop |
| 3 | 1.412 | 0.418 | 1.6222 | plastic, printed 1.643/22.47, asphere |
| 4 | 1.645 | 0.173 | air | asphere |
| 5 | 1.494 | 0.452 | 1.6222 | plastic, printed 1.643/22.47, asphere |
| 6 | 2.605 | 0.308 | air | asphere |
| 7 | -4.842 | 0.333 | 1.6222 | plastic, printed 1.643/22.47, asphere |
| 8 | -1.186 | 0.032 | air | asphere |
| 9 | 1.075 | 0.267 | 1.6222 | plastic, printed 1.643/22.47, asphere |
| 10 | 0.722 | 0.532 | air | asphere |
| 11 | infinity | 0.21 | 1.510 | filter, plane-parallel plate, printed 1.517/64.17 |
| 12 | infinity | 0.3 | air |  |

Materials are indices at the working wavelength.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.86085 | -5.3424E-02 | -6.6551E-02 | 1.3578E-01 | -3.5371E-01 | 3.6368E-01 | -4.1074E-01 | 2.0511E-01 |
| 4 | -0.16378 | -1.6335E-01 | -2.9936E-01 | 4.4389E-01 | -6.8111E-01 | 4.3426E-01 | 7.5065E-03 | -4.9923E-02 |
| 5 | -1.3669 | -1.5405E-01 | -7.6767E-02 | 1.5459E-01 | -8.2803E-01 | 1.2584E+00 | -6.4547E-01 | 1.0571E-01 |
| 6 | -0.48018 | -1.0303E-01 | 7.4024E-02 | -1.0396E+00 | 1.9043E+00 | -1.8461E+00 | 9.3627E-01 | -1.5556E-01 |
| 7 | -374 | -9.3088E-02 | 9.9932E-01 | -6.0355E+00 | 1.5119E+01 | -2.061E+01 | 1.4883E+01 | -4.333E+00 |
| 8 | -0.49534 | 5.0214E-01 | -1.4519E+00 | 2.4229E+00 | -2.0153E+00 | 1.5947E+00 | -1.8563E+00 | 1.1934E+00 |
| 9 | -4.6934 | -3.3121E-01 | -1.7092E-01 | 4.8202E-01 | 8.4188E-02 | -7.9893E-01 | 4.8131E-01 | -4.5439E-02 |
| 10 | -4.7426 | -9.589E-02 | -3.4349E-01 | 7.6472E-01 | -8.0947E-01 | 4.3366E-01 | -1.0999E-01 | 8.3176E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.08 | mm | 0.00832 | printed | Table 1 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Index: the patent prints the index and Abbe number at the d line, but its focal lengths hold for
  infrared light. With the d line indices the focal length would be 0.5 to 4 % off. The indices here
  are calculated from the printed focal lengths of the single lenses; within each patent they agree
  to about 0.002 for the same material. With them focal length and image distance fit.
- Wavelength: not printed. 0.85 um is an estimate from the calculated indices. The filter is taken
  as 1.510 there.
- The table was read by an AI from the text of the patent and traced before it was taken.
