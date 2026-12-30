# Solid folded lens with mirrors, 15.7 mm, example 5

- lens: US11131838B2/example-5
- source: US11131838B2
- example: Table 9 in text.md
- type: camera lens with mirrors
- elements: 6
- surfaces: sphere, even asphere, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.7
- f_number: 1.2
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: AI

## Description

Lens block of 6 elements with a prism-like fold that bends the light at a plane face and focuses it
with a concave aspheric back face, for a camera or a projector with a wide field. By Canon Kabushiki
Kaisha, from the patent "Optical system, and imaging apparatus and projecting apparatus having the
same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Tilts and shifts: a coordinate break first moves the axes, then turns them about x. The numbers
  are worked out from the places and angles of the patent, which are measured from the middle of the
  pupil. An angle of the patent counts the other way.
- XY terms: they are added to the surface height z, with x and y in mm.

## System

- Object at infinity.
- Stop: surface 5.
- F-number 1.2 (across; 3.4 upwards).
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | reference plane |
| 2 | even asphere | 20.2981 | 13.7 | 1.8081 / 22.8 | element 1, asphere |
| 3 | sphere | -46.803 | 1 | 1.92119 / 23.96 | cemented, element 2 |
| 4 | sphere | 8.5436 | 2.6 | 1.7495 / 35.28 | cemented, element 3 |
| 5 | sphere | 19.6271 | 6.5 | 1.83481 / 42.73 | cemented, element 4, stop |
| 6 | sphere | -8.0867 | 2 | 2.001 / 13.4 | cemented, element 5 |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | infinity | -9.799799 | mirror | total reflection inside element 5 |
| 9 | coordinate break |  | 0 |  |  |
| 10 | even asphere | 43.4215 | 9.799799 | mirror | mirror on the back of element 5, asphere |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity | 0.8998999 | air |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | 192.7345 | 3.0002053 | 1.84666 / 23.78 | element 6 |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | -57.7762 | 3.322326 | air |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity | 0.499965 | 1.51633 / 64.1 | cover glass |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity | 0.9058835 | air |  |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 1.16811E-06 | 6.95497E-10 | 8.94365E-11 | -5.03269E-13 | 1.95227E-15 |
| 10 | 0 | 4.01749E-06 | -1.40324E-08 | 2.31039E-11 | -2.04063E-14 | 7.22469E-18 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 7 | 0 | 0 | 25.36 | 0 | 0 | decenter first |
| 9 | 0 | -10.848741 | 0 | 0 | 0 | decenter first |
| 11 | 0 | 10.848741 | 0 | 0 | 0 | decenter first |
| 13 | 0 | 13.54135 | 4.72 | 0 | 0 | decenter first |
| 15 | 0 | -0.0003131 | 0 | 0 | 0 | decenter first |
| 17 | 0 | 0.0002065 | 14.17 | 0 | 0 | decenter first |
| 19 | 0 | -0.0001804 | 0 | 0 | 0 | decenter first |
| 21 | 0 | 0.0001632 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (size, without its sign) | rays near the axis | 15.7 | mm | 0.06 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens faces share nearly one center of curvature (monocentric lens with a mirror).
- Fields: 25 degrees to both sides across, and 8 to 42.5 degrees on one side of the axis upwards.
  The other side is free for the picture.
- The patent gives absolute places and angles of all faces. The thickness and the coordinate breaks
  here are calculated from them. A coordinate break first moves the axes, then turns them about x.
- The angles count so that the light meets all faces in turn; the other sense gives no picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
