# Ultra wide projection lens with a curved mirror, 6.05 mm, F/2.8

- lens: US7116498B2/example-8
- source: US7116498B2
- example: Numerical example 8 (Table 29), in text.md
- type: projection lens
- elements: 17
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.05
- f_number: 2.8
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

- Object at a distance of 307.445 from surface 1.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 14.
- Image plane: the patent does not print the gap behind the last cover glass. The last thickness is
  the paraxial image of the screen.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -100 | mirror | flat mirror that bends the light |
| 2 | even asphere | -324.572 | -15 | 1.49744 / 56.1 | first lens, front surface, light goes in |
| 3 | even asphere | -198.369 | 15 | mirror | back surface of the first lens, reflects inside the plastic |
| 4 | even asphere | -324.572 | 265.143 | air | front surface again, light comes out |
| 5 | sphere | 334.6 | 6.603 | 1.62602 / 57.3 |  |
| 6 | sphere | -253.315 | 0.5 | air |  |
| 7 | sphere | -777.142 | 2.559 | 1.52510 / 56.3 |  |
| 8 | even asphere | 28.105 | 17.648 | air |  |
| 9 | sphere | -34.777 | 4.265 | 1.79362 / 22.8 |  |
| 10 | sphere | 166.767 | 7.1 | air |  |
| 11 | sphere | -188.069 | 12.752 | 1.84888 / 32.6 |  |
| 12 | sphere | -45.463 | 3.199 | 1.53738 / 64.3 |  |
| 13 | sphere | -68.287 | 0.107 | air |  |
| 14 | sphere | 289.215 | 23.329 | 1.77121 / 47.8 |  |
| 15 | sphere | -75.944 | 75.281 | air |  |
| 16 | sphere | infinity | 6.107 | air | stop |
| 17 | sphere | 278.502 | 3.227 | 1.79850 / 22.6 |  |
| 18 | sphere | 2026.526 | 31.639 | air |  |
| 19 | sphere | 3967.637 | 2.559 | 1.84754 / 26.7 |  |
| 20 | sphere | 57.898 | 1.3 | air |  |
| 21 | sphere | 58.173 | 8.767 | 1.48749 / 70.4 |  |
| 22 | sphere | -85.543 | 0.107 | air |  |
| 23 | sphere | 100.347 | 2.559 | 1.80610 / 40.7 |  |
| 24 | sphere | 56.437 | 2.816 | air |  |
| 25 | sphere | 67.016 | 8.203 | 1.49700 / 81.6 |  |
| 26 | sphere | -159.107 | 0.107 | air |  |
| 27 | sphere | 49.191 | 9.268 | 1.49700 / 81.6 |  |
| 28 | sphere | -391.056 | 5 | air |  |
| 29 | sphere | infinity | 35.5 | 1.51680 / 64.2 | prism |
| 30 | sphere | infinity | 23 | 1.84666 / 23.8 | prism |
| 31 | sphere | infinity | 1 | 1.46010 / 60.0 | cover glass |
| 32 | sphere | infinity | 0.7 | 1.51680 / 64.2 | cover glass |
| 33 | sphere | infinity | 0.1406682 | air | last cover glass, image side |
| 34 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|---|
| 2 | -3.9295 | 1.8059E-06 | -2.0022E-09 | -2.4871E-12 | -1.9024E-15 | 1.8124E-19 | 0 |
| 3 | -8.75716 | 0 | 9.65845E-10 | 0 | 8.29949E-15 | -1.37529E-19 | 1.27873E-24 |
| 4 | -3.9295 | 1.8059E-06 | -2.0022E-09 | -2.4871E-12 | -1.9024E-15 | 1.8124E-19 | 0 |
| 8 | 0.01974 | 0 | -5.48037E-07 | 0 | -5.44242E-09 | 7.89234E-12 | -1.65545E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.05 | mm | 0.01 | printed | head of Table 29 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light passes the first plastic lens twice: it goes in, is reflected at its curved back surface
  and comes out again. So it is a mirror and a lens in one, and its front surface is listed twice
  (surfaces 2 and 4).
- Screen size: the magnification is 1/80, so the screen lies up to 1123 mm from the axis, only
  307.445 mm away (before the flat mirror is counted).
- A separate trace of points of the whole screen, up to the corner, shows them sharp in the image
  plane and within 2 % of the right place. That checks the aspheric terms of the mirror, which the
  light on the axis hardly touches.
- Surfaces 2 and 4: the text file spoils the last coefficient ("1.81240E- -19"). The page prints
  1.81240E-19 in the column A8.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
