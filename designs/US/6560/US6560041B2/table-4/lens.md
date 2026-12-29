# Wide-angle projection lens for a mirror chip, 11.2578 mm, F/2.75

- lens: US6560041B2/table-4
- source: US6560041B2
- example: Table 4, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.2578
- f_number: 2.75
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for a rear projection television with a chip of tiny mirrors (DMD), by Hitachi. A
negative front group with an aspheric plastic lens and a positive rear part (retrofocus) leave 40 mm
of free space for the prism that sends the light to the chip. Two surfaces are made aspheric by a
thin layer of resin on glass. The table runs from the screen to the chip.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.203 | 5 | 1.490901 / 58.0 | asphere |
| 2 | 23.856 | 7.977 | air | asphere |
| 3 | 51.569 | 2 | 1.62041 / 60.3 |  |
| 4 | 20.953 | 14.07 | air |  |
| 5 | -33.488 | 2 | 1.74400 / 44.9 |  |
| 6 | 31.698 | 4.65 | air |  |
| 7 | 242.91 | 5.5 | 1.84666 / 23.8 |  |
| 8 | -56.232 | 0.52 | air |  |
| 9 | 32.267 | 7.9 | 1.65412 / 39.6 |  |
| 10 | -135.746 | 24.87 | air |  |
| 11 | infinity | 7.5 | air | stop |
| 12 | -1072.605 | 0.1 | 1.520200 / 52.0 | thin layer of resin, asphere |
| 13 | 5513.648 | 4.69 | 1.49700 / 81.6 |  |
| 14 | -12.467 | 0.5 | air |  |
| 15 | -12.562 | 2 | 1.75520 / 27.5 |  |
| 16 | 24.265 | 7.07 | 1.49700 / 81.6 |  |
| 17 | -24.809 | 0.5 | air |  |
| 18 | -75.256 | 5.66 | 1.49700 / 81.6 |  |
| 19 | -22.694 | 0.1 | 1.520200 / 52.0 | thin layer of resin |
| 20 | -25.996 | 0.5 | air | asphere |
| 21 | 370.391 | 6.07 | 1.84666 / 23.8 |  |
| 22 | -36.397 | 5 | air |  |
| 23 | infinity | 27 | 1.51680 / 64.2 | prism |
| 24 | infinity | 4.5 | air |  |
| 25 | infinity | 2.75 | 1.47200 / 55 | cover glass of the picture chip |
| 26 | infinity | 1.55 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 2.068171 | 3.704251E-07 | -1.773038E-09 | 2.586699E-12 | -1.350369E-15 |
| 2 | -1.080023 | -3.950647E-07 | -1.071853E-08 | 1.462552E-11 | -1.035022E-14 |
| 12 | -6729.726862 | -4.546386E-05 | -1.908974E-07 | 2.662512E-09 | -2.171104E-11 |
| 20 | 1.349085 | 6.028083E-06 | 5.573375E-09 | 1.681841E-11 | 5.542812E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.2578 | mm | 0.03 | printed | below Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1: the patent prints the index 1.499091. Its other tables have 1.490901 for the same
  plastic, and only with that the printed focal length comes out, so two digits are swapped.
- Surface 7: the patent prints the index 0.84666, which no glass can have. It is 1.84666 (Abbe
  number 23.8), a well-known glass.
- Surface 2: the patent prints the thickness 67.977. With 7.977 the focal length is 11.259 mm, as
  printed (11.2578); with 67.977 it is 7.5 mm. The 6 is a misprint.
- The distance of the screen is not printed, so the object is at infinity here. Then the paraxial
  image is about 0.17 mm in front of the printed plane, which fits a screen less than a meter away.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
