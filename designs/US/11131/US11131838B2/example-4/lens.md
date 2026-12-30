# Solid folded lens with mirrors, 28.5 mm, example 4

- lens: US11131838B2/example-4
- source: US11131838B2
- example: Table 7 in text.md
- type: camera lens with mirrors
- elements: 5
- surfaces: sphere, even asphere, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.5
- f_number: 2.0
- half_field_deg: 53
- wavelength_um: 0.5876
- reading: AI

## Description

Lens block of 5 elements that bends the light at a plane face and focuses it with a concave aspheric
back face, for a camera or a projector with a wide field. By Canon Kabushiki Kaisha, from the patent
"Optical system, and imaging apparatus and projecting apparatus having the same".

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
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | reference plane |
| 2 | even asphere | 33.7031 | 17.254 | 1.7847 / 26.3 | element 1, asphere |
| 3 | sphere | 105.0791 | 1.9 | 1.7552 / 27.6 | cemented, element 2 |
| 4 | sphere | 15.3768 | 10.433 | 1.60625 / 63.7 | cemented, element 3 |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | -10.857403 | mirror | plane mirror inside element 3, stop |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | -123.0968 | -4.6421323 | 2.0027 / 19.3 | element 4 |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | -142.3386 | -6.6210815 | 1.58998 / 68.3 | element 5 |
| 11 | coordinate break |  | 0 |  |  |
| 12 | even asphere | 96.5397 | 6.6210815 | mirror | mirror on the back of element 5, asphere |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | -142.3386 | 4.6421323 | 2.0027 / 19.3 | element 4 again |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | -123.0968 | 9.9997392 | 1.60625 / 63.7 | element 3 again |
| 17 | coordinate break |  | 0 |  |  |
| 18 | even asphere | -5.4348 | 0.1001238 | air | asphere |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity | 0.4997298 | 1.51633 / 64.1 | cover glass |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | infinity | 1.0001025 | air |  |
| 23 | coordinate break |  | 0 |  |  |
| 24 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.908667 | 2.49692E-06 | 8.75449E-10 | -2.17506E-13 | 1.54947E-15 | -1.68124E-18 |
| 12 | 5.35395 | -1.43147E-06 | 2.54674E-10 | -7.58435E-13 | 2.75547E-16 | -1.18799E-19 |
| 18 | -277.506 | -6.95701E-06 | 1.32196E-08 | -9.53814E-12 | 2.48397E-15 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 20 | 0 | 0 | decenter first |
| 7 | 0 | 3.9518768 | 20 | 0 | 0 | decenter first |
| 9 | 0 | 0.0001239 | 0 | 0 | 0 | decenter first |
| 11 | 0 | 6.64e-05 | 0 | 0 | 0 | decenter first |
| 13 | 0 | -6.64e-05 | 0 | 0 | 0 | decenter first |
| 15 | 0 | -0.0001239 | 0 | 0 | 0 | decenter first |
| 17 | 0 | -0.0003806 | 0 | 0 | 0 | decenter first |
| 19 | 0 | 0.0004678 | 0 | 0 | 0 | decenter first |
| 21 | 0 | 0.0002874 | 0 | 0 | 0 | decenter first |
| 23 | 0 | -0.0001913 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (size, without its sign) | rays near the axis | 28.5 | mm | 0.06 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens faces share nearly one center of curvature (monocentric lens with a mirror).
- Fields: 25 degrees to both sides across, and 15 to 53 degrees on one side of the axis upwards. The
  other side is free for the picture.
- The patent gives absolute places and angles of all faces. The thickness and the coordinate breaks
  here are calculated from them. A coordinate break first moves the axes, then turns them about x.
- The angles count so that the light meets all faces in turn; the other sense gives no picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
