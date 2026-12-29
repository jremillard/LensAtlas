# Ultra wide projection lens with a curved mirror, 4 mm, F/2.8

- lens: US7116498B2/example-5
- source: US7116498B2
- example: Numerical example 5 (Table 17), in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere, conic, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.0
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

- Object at a distance of 161.12 from surface 1.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 14.5.
- Image plane: the patent does not print the gap behind the last cover glass. The last thickness is
  the paraxial image of the screen.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -70 | mirror | flat mirror that bends the light |
| 2 | conic | -666.778 | -15 | 1.52510 / 56.3 | first lens, front surface, light goes in |
| 3 | even asphere | -239.728 | 15 | mirror | back surface of the first lens, reflects inside the plastic |
| 4 | conic | -666.778 | 510.571 | air | front surface again, light comes out |
| 5 | sphere | 71.96 | 31 | 1.84793 / 35.7 |  |
| 6 | sphere | 100.575 | 0.7 | air |  |
| 7 | sphere | 93.726 | 8 | 1.52510 / 56.3 |  |
| 8 | even asphere | 30.358 | 22.248 | air |  |
| 9 | sphere | -103.029 | 4.265 | 1.79850 / 22.6 |  |
| 10 | sphere | 58.306 | 17.598 | air |  |
| 11 | sphere | -44.33 | 14.8 | 1.74804 / 51.8 |  |
| 12 | sphere | -52.627 | 7.609 | air |  |
| 13 | sphere | 598.125 | 14 | 1.79149 / 46.1 |  |
| 14 | sphere | -135.161 | 13.772 | air |  |
| 15 | sphere | 86.164 | 16.8 | 1.77020 / 24.6 |  |
| 16 | sphere | 290.784 | 15.49 | air |  |
| 17 | sphere | -522.081 | 11 | 1.56202 / 42.6 |  |
| 18 | sphere | 47.385 | 1.59 | air |  |
| 19 | sphere | 50.43 | 10 | 1.49864 / 68.9 |  |
| 20 | sphere | -90.566 | 31.67 | air |  |
| 21 | sphere | infinity | 4.107 | air | stop |
| 22 | sphere | -47.047 | 3.227 | 1.51212 / 65.8 |  |
| 23 | sphere | -76.775 | 1.509 | air |  |
| 24 | sphere | 57.904 | 2.559 | 1.57718 / 38.2 |  |
| 25 | sphere | 36.179 | 9.88 | air |  |
| 26 | sphere | -357.091 | 8.767 | 1.49700 / 81.6 |  |
| 27 | sphere | -22.139 | 0.5 | air |  |
| 28 | sphere | -22.25 | 2.559 | 1.80610 / 40.7 |  |
| 29 | sphere | -43.625 | 11.202 | air |  |
| 30 | sphere | 375.797 | 8.203 | 1.49700 / 81.6 |  |
| 31 | sphere | -59.342 | 0.107 | air |  |
| 32 | sphere | 83.57 | 9.268 | 1.49700 / 81.6 |  |
| 33 | sphere | -85.37 | 12 | air |  |
| 34 | sphere | infinity | 27 | 1.84666 / 23.8 | prism |
| 35 | sphere | infinity | 21 | 1.84666 / 23.8 | prism |
| 36 | sphere | infinity | 2 | 1.51680 / 64.2 | cover glass |
| 37 | sphere | infinity | 1.1 | 1.51680 / 64.2 | cover glass |
| 38 | sphere | infinity | 0.1726439 | air | last cover glass, image side |
| 39 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -8.07721 | 0 | 0 | 0 | 0 |
| 3 | -8.07974 | -3.67539E-10 | 7.4765E-15 | -4.70348E-20 | 1.08528E-25 |
| 4 | -8.07721 | 0 | 0 | 0 | 0 |
| 8 | -0.68911 | 2.73512E-06 | 1.11794E-09 | 3.68257E-13 | 1.66269E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.01 | printed | head of Table 17 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light passes the first plastic lens twice: it goes in, is reflected at its curved back surface
  and comes out again. So it is a mirror and a lens in one, and its front surface is listed twice
  (surfaces 2 and 4).
- Screen size: the magnification is 1/80, so the screen lies up to 1163 mm from the axis, only
  161.12 mm away (before the flat mirror is counted).
- A separate trace of points of the whole screen, up to the corner, shows them sharp in the image
  plane and within 2 % of the right place. That checks the aspheric terms of the mirror, which the
  light on the axis hardly touches.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
