# Ultra wide projection lens with a curved mirror, 6.2 mm, F/2.6

- lens: US7116498B2/example-7
- source: US7116498B2
- example: Numerical example 7 (Table 25), in text.md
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

- Object at a distance of 262.299 from surface 1.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 14.
- Image plane: the patent does not print the gap behind the last cover glass. The last thickness is
  the paraxial image of the screen.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -185.008 | mirror | flat mirror that bends the light |
| 2 | even asphere | -267.253 | -15 | 1.49744 / 56.1 | first lens, front surface, light goes in |
| 3 | even asphere | -138.885 | 15 | mirror | back surface of the first lens, reflects inside the plastic |
| 4 | even asphere | -267.253 | 77.611 | air | front surface again, light comes out |
| 5 | sphere | 50.86 | 2.967 | 1.52510 / 56.3 |  |
| 6 | even asphere | 25.176 | 18.562 | air |  |
| 7 | sphere | -89.818 | 2.318 | 1.84666 / 23.8 |  |
| 8 | sphere | 46.962 | 6.873 | air |  |
| 9 | sphere | infinity | 75 | 1.51680 / 64.2 | glass block for a prism |
| 10 | sphere | infinity | 0.798 | air |  |
| 11 | sphere | 390.748 | 28.1 | 1.83400 / 37.3 |  |
| 12 | sphere | -158.706 | 8.785 | air |  |
| 13 | sphere | 67.56 | 11.641 | 1.83400 / 37.3 |  |
| 14 | sphere | 199.972 | 50.481 | air |  |
| 15 | sphere | 48.484 | 2.203 | 1.71300 / 53.9 |  |
| 16 | sphere | 68.276 | 0.1 | air |  |
| 17 | sphere | infinity | 3.499 | air | stop |
| 18 | even asphere | -1003.771 | 5.945 | 1.80610 / 40.7 |  |
| 19 | sphere | 89.902 | 2.825 | air |  |
| 20 | sphere | -101.483 | 2.559 | 1.80518 / 25.5 |  |
| 21 | sphere | 94.367 | 0.507 | air |  |
| 22 | sphere | 47.471 | 8.767 | 1.49700 / 81.6 |  |
| 23 | sphere | -27.544 | 0.107 | air |  |
| 24 | sphere | -608.795 | 2.559 | 1.80610 / 40.7 |  |
| 25 | even asphere | 57.288 | 25.407 | air |  |
| 26 | sphere | 118.211 | 8.203 | 1.49700 / 81.6 |  |
| 27 | sphere | -88.317 | 0.107 | air |  |
| 28 | sphere | 124.658 | 9.268 | 1.49700 / 81.6 |  |
| 29 | sphere | -70.721 | 5 | air |  |
| 30 | sphere | infinity | 35.5 | 1.51680 / 64.2 | prism |
| 31 | sphere | infinity | 23 | 1.84666 / 23.8 | prism |
| 32 | sphere | infinity | 1 | 1.46010 / 60.0 | cover glass |
| 33 | sphere | infinity | 0.7 | 1.51680 / 64.2 | cover glass |
| 34 | sphere | infinity | 1.125354 | air | last cover glass, image side |
| 35 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|---|
| 2 | 1.82652 | 0 | -5.30977E-08 | 0 | 5.67083E-12 | -8.3737E-17 | 0 |
| 3 | -11.94 | 4.0629E-07 | -4.2942E-08 | 3.4459E-12 | 1.9956E-12 | -1.0902E-18 | -1.4911E-21 |
| 4 | 1.82652 | 0 | -5.30977E-08 | 0 | 5.67083E-12 | -8.3737E-17 | 0 |
| 6 | -1.6055 | 2.1376E-05 | 7.8089E-06 | 5.1645E-08 | -1.0638E-09 | 7.5807E-13 | -8.6442E-15 |
| 18 | 0 | 0 | -6.18852E-06 | 0 | -3.23138E-09 | -5.51008E-11 | 1.54364E-13 |
| 25 | 1.940023 | 0 | 3.3566E-06 | 0 | 1.70627E-09 | -6.32274E-12 | 3.80912E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.01 | printed | head of Table 25 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light passes the first plastic lens twice: it goes in, is reflected at its curved back surface
  and comes out again. So it is a mirror and a lens in one, and its front surface is listed twice
  (surfaces 2 and 4).
- Screen size: the magnification is 1/80, so the screen lies up to 1125 mm from the axis, only
  262.299 mm away (before the flat mirror is counted).
- A separate trace of points of the whole screen, up to the corner, shows them sharp in the image
  plane and within 2 % of the right place. That checks the aspheric terms of the mirror, which the
  light on the axis hardly touches.
- Surface 18 (s17 in the patent): the patent prints A4 = -6.18852E-05. With -6.18852E-06, close to
  Examples 4 and 6, the path difference on the axis falls from about 290 wavelengths to 0.04.
  Corrected here.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
