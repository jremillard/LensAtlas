# Ultra wide projection lens with a curved mirror, 6.315 mm, F/2.6

- lens: US7116498B2/example-4
- source: US7116498B2
- example: Numerical example 4 (Table 13), in text.md
- type: projection lens
- elements: 17
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.315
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

- Object at a distance of 272.425 from surface 1.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 14.
- Image plane: the patent does not print the gap behind the last cover glass. The last thickness is
  the paraxial image of the screen.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -185 | mirror | flat mirror that bends the light |
| 2 | even asphere | -264.535 | -15 | 1.49744 / 56.1 | first lens, front surface, light goes in |
| 3 | even asphere | -138.71 | 15 | mirror | back surface of the first lens, reflects inside the plastic |
| 4 | even asphere | -264.535 | 70.05 | air | front surface again, light comes out |
| 5 | sphere | 51.686 | 2.967 | 1.52510 / 56.3 |  |
| 6 | even asphere | 24.344 | 17.976 | air |  |
| 7 | sphere | -96.936 | 2.318 | 1.84666 / 23.8 |  |
| 8 | sphere | 46.115 | 6.948 | air |  |
| 9 | sphere | infinity | 80.835 | 1.51680 / 64.200 | glass block for a prism |
| 10 | sphere | infinity | 0.195 | air |  |
| 11 | sphere | 262.123 | 28.1 | 1.83400 / 37.3 |  |
| 12 | sphere | -186.456 | 13.412 | air |  |
| 13 | sphere | 67.426 | 11.123 | 1.83400 / 37.3 |  |
| 14 | sphere | 166.51 | 49.698 | air |  |
| 15 | sphere | 53.729 | 2.453 | 1.71300 / 53.9 |  |
| 16 | sphere | 91.801 | 0.1 | air |  |
| 17 | sphere | infinity | 4.775 | air | stop |
| 18 | even asphere | 1577.829 | 5.945 | 1.80610 / 40.7 |  |
| 19 | sphere | 88.332 | 2.825 | air |  |
| 20 | sphere | -86.808 | 2.559 | 1.80518 / 25.5 |  |
| 21 | sphere | 113.09 | 0.507 | air |  |
| 22 | sphere | 52.397 | 8.767 | 1.49700 / 81.6 |  |
| 23 | sphere | -28.34 | 0.107 | air |  |
| 24 | sphere | -831.833 | 2.559 | 1.80610 / 40.7 |  |
| 25 | even asphere | 54.443 | 25.407 | air |  |
| 26 | sphere | 107.56 | 8.203 | 1.49700 / 81.6 |  |
| 27 | sphere | -97.807 | 0.107 | air |  |
| 28 | sphere | 125.792 | 9.268 | 1.49700 / 81.6 |  |
| 29 | sphere | -71.509 | 5 | air |  |
| 30 | sphere | infinity | 35.5 | 1.51680 / 64.2 | prism |
| 31 | sphere | infinity | 23 | 1.84666 / 23.8 | prism |
| 32 | sphere | infinity | 1 | 1.46010 / 60.0 | cover glass |
| 33 | sphere | infinity | 0.7 | 1.51680 / 64.2 | cover glass |
| 34 | sphere | infinity | 1.035598 | air | last cover glass, image side |
| 35 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.75803 | -6.15235E-08 | 5.75012E-12 | -7.00202E-17 | 0 |
| 3 | -12.92508 | -4.43591E-08 | 2.1072E-12 | -2.33211E-18 | -1.25537E-21 |
| 4 | 1.75803 | -6.15235E-08 | 5.75012E-12 | -7.00202E-17 | 0 |
| 6 | -1.45678 | 9.42139E-06 | -3.72048E-10 | 3.67301E-12 | -1.22045E-14 |
| 18 | 0 | -5.66947E-06 | -2.90501E-09 | -4.5629E-11 | 1.23761E-13 |
| 25 | 1.608862 | 2.90817E-06 | 5.58643E-10 | -7.511E-12 | 3.30174E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.315 | mm | 0.01 | printed | head of Table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light passes the first plastic lens twice: it goes in, is reflected at its curved back surface
  and comes out again. So it is a mirror and a lens in one, and its front surface is listed twice
  (surfaces 2 and 4).
- Screen size: the magnification is 1/80, so the screen lies up to 1123 mm from the axis, only
  272.425 mm away (before the flat mirror is counted).
- A separate trace of points of the whole screen, up to the corner, shows them sharp in the image
  plane and within 2 % of the right place. That checks the aspheric terms of the mirror, which the
  light on the axis hardly touches.
- Surface 3 (the mirror): the patent prints the radius +138.170. The minus sign is missing, as in
  all other examples, and two digits are swapped: only -138.710 gives the printed focal length of
  the first group (-0.0170952 per mm in Table 15) and of the lens (6.315 mm). Corrected here.
- Surface 3: the patent prints A8 = +2.33211E-18. With it no light from the corner of the picture
  gets through the stop. With the minus sign all points of the picture are sharp and stand where
  they should within 1 %. Most likely a misprint, corrected here.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.2 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
