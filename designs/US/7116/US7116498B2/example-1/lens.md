# Ultra wide projection lens with a curved mirror, 6.292 mm, F/2.6

- lens: US7116498B2/example-1
- source: US7116498B2
- example: Numerical example 1 (Table 1), in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.292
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

- Object at a distance of 252.566 from surface 1.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 14.
- Image plane: the patent does not print the gap behind the last cover glass. The last thickness is
  the paraxial image of the screen.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -185.008 | mirror | flat mirror that bends the light |
| 2 | even asphere | -428.258 | -15 | 1.49744 / 56.1 | first lens, front surface, light goes in |
| 3 | even asphere | -223.054 | 15 | mirror | back surface of the first lens, reflects inside the plastic |
| 4 | even asphere | -428.258 | 96.743 | air | front surface again, light comes out |
| 5 | sphere | 84.086 | 5.024 | 1.52510 / 56.3 |  |
| 6 | even asphere | 26.998 | 23.816 | air |  |
| 7 | sphere | -114.999 | 2.945 | 1.84666 / 23.8 |  |
| 8 | sphere | 62.868 | 84.694 | air |  |
| 9 | sphere | 645.654 | 7.709 | 1.83400 / 37.3 |  |
| 10 | sphere | -249.064 | 3.449 | air |  |
| 11 | sphere | 200.243 | 10 | 1.83400 / 37.3 |  |
| 12 | sphere | -1494.025 | 50.192 | air |  |
| 13 | sphere | 63.194 | 5.323 | 1.71300 / 53.9 |  |
| 14 | sphere | 73.458 | 54.217 | air |  |
| 15 | sphere | infinity | 9.565 | air | stop |
| 16 | even asphere | -112.377 | 1.166 | 1.80160 / 40.7 |  |
| 17 | sphere | 113.837 | 0.398 | air |  |
| 18 | sphere | 35.191 | 3.325 | 1.80518 / 25.5 |  |
| 19 | sphere | 32.692 | 2.729 | air |  |
| 20 | sphere | 49.957 | 13.519 | 1.49700 / 81.6 |  |
| 21 | sphere | -36.811 | 0.1 | air |  |
| 22 | sphere | -213.919 | 7.251 | 1.80610 / 40.7 |  |
| 23 | sphere | 51.043 | 3.021 | air |  |
| 24 | sphere | 68.827 | 11.799 | 1.49700 / 81.6 |  |
| 25 | sphere | -71.273 | 24.218 | air |  |
| 26 | sphere | 86.839 | 10.539 | 1.49700 / 81.6 |  |
| 27 | sphere | -72.559 | 5 | air |  |
| 28 | sphere | infinity | 35.5 | 1.51680 / 64.2 | prism |
| 29 | sphere | infinity | 23 | 1.84666 / 23.8 | prism |
| 30 | sphere | infinity | 1 | 1.46010 / 60.0 | cover glass |
| 31 | sphere | infinity | 0.7 | 1.51680 / 64.2 | cover glass |
| 32 | sphere | infinity | 1.872972 | air | last cover glass, image side |
| 33 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 2.9617 | -2.21228E-08 | 1.19295E-12 | -1.00952E-17 | 0 |
| 3 | -16.60312 | -1.23716E-08 | 2.15739E-13 | 5.17424E-18 | -1.41079E-22 |
| 4 | 2.9617 | -2.21228E-08 | 1.19295E-12 | -1.00952E-17 | 0 |
| 6 | -1.79485 | 8.17503E-06 | -2.46046E-09 | 2.68911E-12 | -2.33695E-15 |
| 16 | 0 | -4.75118E-06 | 7.45378E-10 | -2.22092E-11 | 5.37937E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.292 | mm | 0.01 | printed | head of Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light passes the first plastic lens twice: it goes in, is reflected at its curved back surface
  and comes out again. So it is a mirror and a lens in one, and its front surface is listed twice
  (surfaces 2 and 4).
- Screen size: the magnification is 1/80, so the screen lies up to 1124 mm from the axis, only
  252.566 mm away (before the flat mirror is counted).
- A separate trace of points of the whole screen, up to the corner, shows them sharp in the image
  plane and within 2 % of the right place. That checks the aspheric terms of the mirror, which the
  light on the axis hardly touches.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.2 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
