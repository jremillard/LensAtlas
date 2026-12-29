# Ultra wide projection lens with a curved mirror, 6.2 mm, F/2.6

- lens: US7116498B2/example-6
- source: US7116498B2
- example: Numerical example 6 (Table 21), in text.md
- type: projection lens
- elements: 17
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.2
- f_number: 2.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens for very thin rear projection televisions, by Sony. The first element is a plastic
lens whose back is a mirror. It spreads the light to more than 60 degrees from the axis, so that the
screen can be very close. Behind it come four groups of ordinary lenses and the color prism. The
table runs from the screen to the picture chip.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 260.868 from surface 1.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 14.
- Image plane: the patent does not print the gap behind the last cover glass. The last thickness is
  the paraxial image of the screen.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -185.008 | mirror | flat mirror that bends the light |
| 2 | even asphere | -266.159 | -15 | 1.49744 / 56.1 | first lens, front surface, light goes in |
| 3 | even asphere | -142.277 | 15 | mirror | back surface of the first lens, reflects inside the plastic |
| 4 | even asphere | -266.159 | 82.441 | air | front surface again, light comes out |
| 5 | sphere | 48.709 | 2.967 | 1.52510 / 56.3 |  |
| 6 | even asphere | 25.121 | 19.049 | air |  |
| 7 | sphere | -95.514 | 2.318 | 1.84666 / 23.8 |  |
| 8 | sphere | 46.558 | 12.948 | air |  |
| 9 | sphere | infinity | 75 | 1.51680 / 64.200 | glass block for a prism |
| 10 | sphere | infinity | 0.234 | air |  |
| 11 | sphere | 262.499 | 28.1 | 1.83400 / 37.3 |  |
| 12 | sphere | -193.693 | 13.655 | air |  |
| 13 | sphere | 65.519 | 11.644 | 1.83400 / 37.3 |  |
| 14 | sphere | 155.375 | 48.383 | air |  |
| 15 | sphere | 41.361 | 4.001 | 1.71300 / 53.9 |  |
| 16 | sphere | 69.312 | 0.1 | air |  |
| 17 | sphere | infinity | 3.956 | air | stop |
| 18 | even asphere | -633.631 | 5.945 | 1.80610 / 40.7 |  |
| 19 | sphere | 65.188 | 2.825 | air |  |
| 20 | sphere | -148.298 | 2.559 | 1.80518 / 25.5 |  |
| 21 | sphere | 68.982 | 0.507 | air |  |
| 22 | sphere | 39.761 | 8.767 | 1.49700 / 81.6 |  |
| 23 | sphere | -28.923 | 0.107 | air |  |
| 24 | sphere | -975.122 | 2.559 | 1.80610 / 40.7 |  |
| 25 | even asphere | 52.856 | 25.407 | air |  |
| 26 | sphere | 109.232 | 8.203 | 1.49700 / 81.6 |  |
| 27 | sphere | -91.908 | 0.107 | air |  |
| 28 | sphere | 117.155 | 9.268 | 1.49700 / 81.6 |  |
| 29 | sphere | -72.075 | 5 | air |  |
| 30 | sphere | infinity | 35.5 | 1.51680 / 64.2 | prism |
| 31 | sphere | infinity | 23 | 1.84666 / 23.8 | prism |
| 32 | sphere | infinity | 1 | 1.46010 / 60.0 | cover glass |
| 33 | sphere | infinity | 0.7 | 1.51680 / 64.2 | cover glass |
| 34 | sphere | infinity | 1.036073 | air | last cover glass, image side |
| 35 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|---|
| 2 | 1.80442 | 0 | -5.90468E-08 | 0 | 5.65345E-12 | -7.83526E-17 | 0 |
| 3 | -11.3 | 2.4653E-07 | -4.3997E-08 | 1.5273E-13 | 1.9925E-12 | -1.9109E-19 | -1.4343E-21 |
| 4 | 1.80442 | 0 | -5.90468E-08 | 0 | 5.65345E-12 | -7.83526E-17 | 0 |
| 6 | -1.42191 | 0 | 7.55135E-06 | 0 | -2.45815E-10 | 3.08865E-13 | -7.07439E-15 |
| 18 | 0 | 0 | -5.86994E-06 | 0 | 6.83655E-10 | -5.54734E-11 | 1.56926E-13 |
| 25 | 1.90786 | 0 | 3.29145E-06 | 0 | 2.60907E-09 | -4.14998E-12 | 5.84924E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.01 | printed | head of Table 21 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light passes the first plastic lens twice: it goes in, is reflected at its curved back surface
  and comes out again. So it is a mirror and a lens in one, and its front surface is listed twice
  (surfaces 2 and 4).
- Screen size: the magnification is 1/80, so the screen lies up to 1123 mm from the axis, only
  260.868 mm away (before the flat mirror is counted).
- A separate trace of points of the whole screen, up to the corner, shows them sharp in the image
  plane and within 2 % of the right place. That checks the aspheric terms of the mirror, which the
  light on the axis hardly touches.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
