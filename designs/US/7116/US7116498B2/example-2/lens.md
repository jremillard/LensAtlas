# Ultra wide projection lens with a curved mirror, 6.1 mm, F/2.6

- lens: US7116498B2/example-2
- source: US7116498B2
- example: Numerical example 2 (Table 5), in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.1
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

- Object at a distance of 261.251 from surface 1.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 14.
- Image plane: the patent does not print the gap behind the last cover glass. The last thickness is
  the paraxial image of the screen.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -160 | mirror | flat mirror that bends the light |
| 2 | even asphere | -420.456 | -15 | 1.49744 / 56.1 | first lens, front surface, light goes in |
| 3 | even asphere | -195.142 | 15 | mirror | back surface of the first lens, reflects inside the plastic |
| 4 | even asphere | -420.456 | 169.096 | air | front surface again, light comes out |
| 5 | sphere | 264.203 | 2.967 | 1.52510 / 56.3 |  |
| 6 | even asphere | 29.646 | 19.851 | air |  |
| 7 | sphere | -42.773 | 2.318 | 1.84666 / 23.8 |  |
| 8 | sphere | 156.162 | 20.759 | air |  |
| 9 | sphere | -299.067 | 19.069 | 1.83400 / 37.3 |  |
| 10 | sphere | -60.988 | 0.55 | air |  |
| 11 | sphere | 94.898 | 14.834 | 1.83400 / 37.3 |  |
| 12 | sphere | 463.486 | 70.677 | air |  |
| 13 | sphere | 1354.292 | 25.988 | 1.71300 / 53.9 |  |
| 14 | sphere | -247.044 | 0.1 | air |  |
| 15 | sphere | infinity | 6.107 | air | stop |
| 16 | even asphere | -1310.269 | 5.945 | 1.80160 / 40.7 |  |
| 17 | sphere | 177.164 | 2.825 | air |  |
| 18 | sphere | -149.539 | 2.559 | 1.80518 / 25.5 |  |
| 19 | sphere | 165.53 | 0.507 | air |  |
| 20 | sphere | 61.961 | 8.767 | 1.49700 / 81.6 |  |
| 21 | sphere | -46.823 | 0.107 | air |  |
| 22 | sphere | 62.575 | 2.559 | 1.80610 / 40.7 |  |
| 23 | sphere | 38.15 | 25.407 | air |  |
| 24 | sphere | 127.422 | 8.203 | 1.49700 / 81.6 |  |
| 25 | sphere | -91.242 | 0.107 | air |  |
| 26 | sphere | 121.089 | 9.268 | 1.49700 / 81.6 |  |
| 27 | sphere | -76.718 | 5 | air |  |
| 28 | sphere | infinity | 35.5 | 1.51680 / 64.2 | prism |
| 29 | sphere | infinity | 23 | 1.84666 / 23.8 | prism |
| 30 | sphere | infinity | 1 | 1.46010 / 60.0 | cover glass |
| 31 | sphere | infinity | 0.7 | 1.51680 / 64.2 | cover glass |
| 32 | sphere | infinity | 1.606313 | air | last cover glass, image side |
| 33 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.87674 | 6.66165E-09 | 2.85628E-13 | -2.54281E-18 | 0 |
| 3 | -12.16085 | -1.38944E-09 | 1.06919E-13 | -3.09915E-19 | -2.48671E-23 |
| 4 | 1.87674 | 6.66165E-09 | 2.85628E-13 | -2.54281E-18 | 0 |
| 6 | -0.74094 | 3.96352E-06 | -1.87065E-09 | 4.54798E-12 | -4.09213E-15 |
| 16 | -28164.26895 | -5.04107E-06 | 1.33506E-08 | -8.17436E-11 | 1.94347E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.1 | mm | 0.01 | printed | head of Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light passes the first plastic lens twice: it goes in, is reflected at its curved back surface
  and comes out again. So it is a mirror and a lens in one, and its front surface is listed twice
  (surfaces 2 and 4).
- Screen size: the magnification is 1/80, so the screen lies up to 1123 mm from the axis, only
  261.251 mm away (before the flat mirror is counted).
- A separate trace of points of the whole screen, up to the corner, shows them sharp in the image
  plane and within 2 % of the right place. That checks the aspheric terms of the mirror, which the
  light on the axis hardly touches.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
