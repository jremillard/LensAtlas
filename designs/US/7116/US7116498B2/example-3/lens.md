# Ultra wide projection lens with a curved mirror, 3.75 mm, F/2.6

- lens: US7116498B2/example-3
- source: US7116498B2
- example: Numerical example 3 (Table 9), in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere, conic, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.75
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

- Object at a distance of 164.747 from surface 1.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 14.
- Image plane: the patent does not print the gap behind the last cover glass. The last thickness is
  the paraxial image of the screen.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -70 | mirror | flat mirror that bends the light |
| 2 | conic | -284.477 | -15 | 1.52510 / 56.3 | first lens, front surface, light goes in |
| 3 | even asphere | -155.966 | 15 | mirror | back surface of the first lens, reflects inside the plastic |
| 4 | conic | -284.477 | 284.228 | air | front surface again, light comes out |
| 5 | sphere | 80.393 | 25.553 | 1.80880 / 28.0 |  |
| 6 | sphere | 63.116 | 5.387 | air |  |
| 7 | sphere | 88.008 | 8 | 1.52510 / 56.3 |  |
| 8 | even asphere | 28.726 | 24.884 | air |  |
| 9 | sphere | -57.864 | 4.265 | 1.79860 / 22.6 |  |
| 10 | sphere | 114.962 | 12.058 | air |  |
| 11 | sphere | -88.666 | 14.704 | 1.74803 / 44.5 |  |
| 12 | sphere | -76.468 | 8.148 | air |  |
| 13 | sphere | 377.996 | 15.75 | 1.66051 / 55.4 |  |
| 14 | sphere | -86.287 | 0.48 | air |  |
| 15 | sphere | 77.164 | 16.8 | 1.80338 / 23.1 |  |
| 16 | sphere | 203.307 | 11.248 | air |  |
| 17 | sphere | -606.795 | 10.241 | 1.69260 / 37.4 |  |
| 18 | sphere | 62.373 | 5.648 | air |  |
| 19 | sphere | 83.384 | 26.116 | 1.50225 / 60.7 |  |
| 20 | sphere | -131.79 | 45.778 | air |  |
| 21 | sphere | infinity | 4.107 | air | stop |
| 22 | sphere | 76.485 | 3.227 | 1.79798 / 22.6 |  |
| 23 | sphere | 629.432 | 5.795 | air |  |
| 24 | sphere | -151.115 | 2.559 | 1.67012 / 28.5 |  |
| 25 | sphere | 45.1 | 4.314 | air |  |
| 26 | sphere | 624.5 | 8.767 | 1.49700 / 81.6 |  |
| 27 | sphere | -21.779 | 0.5 | air |  |
| 28 | sphere | -21.91 | 2.559 | 1.80610 / 40.7 |  |
| 29 | sphere | -40.996 | 15.533 | air |  |
| 30 | sphere | 251.996 | 8.203 | 1.49700 / 81.6 |  |
| 31 | sphere | -64.418 | 0.107 | air |  |
| 32 | sphere | 84.897 | 9.268 | 1.49700 / 81.6 |  |
| 33 | sphere | -89.681 | 12 | air |  |
| 34 | sphere | infinity | 27 | 1.84666 / 23.8 | prism |
| 35 | sphere | infinity | 21 | 1.84666 / 23.8 | prism |
| 36 | sphere | infinity | 2 | 1.51680 / 64.2 | cover glass |
| 37 | sphere | infinity | 0.8710166 | air | last cover glass, image side |
| 38 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -5.36319 | 0 | 0 | 0 | 0 |
| 3 | -6.48508 | 2.0023E-10 | 5.7801E-15 | -8.15674E-20 | 3.33126E-25 |
| 4 | -5.36319 | 0 | 0 | 0 | 0 |
| 8 | -0.64048 | 2.27246E-06 | -1.05266E-09 | 1.78691E-12 | -1.02877E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.75 | mm | 0.006 | printed | head of Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light passes the first plastic lens twice: it goes in, is reflected at its curved back surface
  and comes out again. So it is a mirror and a lens in one, and its front surface is listed twice
  (surfaces 2 and 4).
- Screen size: the magnification is 1/80, so the screen lies up to 1122 mm from the axis, only
  164.747 mm away (before the flat mirror is counted).
- A separate trace of points of the whole screen, up to the corner, shows them sharp in the image
  plane and within 2 % of the right place. That checks the aspheric terms of the mirror, which the
  light on the axis hardly touches.
- Surface 4: the patent prints the thickness 248.228. With 284.228 the first two groups together
  have the printed focal length (-0.1946875 per mm in Table 11), the lens as a whole too (3.75 mm),
  and the magnification is the same as in all other examples. Two digits are swapped; corrected
  here.
- Surface 28 (s27 in the patent): the patent prints the radius +21.910. Only -21.910 gives the
  printed focal length of the fourth group (Table 11). The minus sign is missing; corrected here.
- Surface 8: the patent prints "-1.05266-09" for A6; read as -1.05266E-09.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
