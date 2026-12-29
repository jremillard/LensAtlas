# Wide-angle projection lens for a mirror chip, 11.25 mm, F/2.75

- lens: US6560041B2/table-3
- source: US6560041B2
- example: Table 3, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.25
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
| 1 | 60.605 | 5 | 1.490901 / 58.0 | asphere |
| 2 | 24.903 | 6.5 | air | asphere |
| 3 | 43.695 | 2 | 1.62041 / 60.3 |  |
| 4 | 19.327 | 15.35 | air |  |
| 5 | -36.121 | 2 | 1.74400 / 44.9 |  |
| 6 | 31.698 | 4.52 | air |  |
| 7 | 135.746 | 5.1 | 1.84666 / 23.8 |  |
| 8 | -64.108 | 0.5 | air |  |
| 9 | 31.252 | 7.97 | 1.65412 / 39.6 |  |
| 10 | -194.4 | 26.06 | air |  |
| 11 | infinity | 7 | air | stop |
| 12 | -273.905 | 0.1 | 1.520200 / 52.0 | thin layer of resin, asphere |
| 13 | -280.909 | 4.66 | 1.49700 / 81.6 |  |
| 14 | -12.338 | 0.5 | air |  |
| 15 | -12.754 | 2 | 1.75520 / 27.5 |  |
| 16 | 23.486 | 6.87 | 1.49700 / 81.6 |  |
| 17 | -25.81 | 0.5 | air |  |
| 18 | -78.468 | 6.04 | 1.49700 / 81.6 |  |
| 19 | -21.737 | 0.1 | 1.520200 / 52.0 | thin layer of resin |
| 20 | -24.296 | 0.5 | air | asphere |
| 21 | 470.507 | 5.93 | 1.84666 / 23.8 |  |
| 22 | -36.23 | 5 | air |  |
| 23 | infinity | 27 | 1.51680 / 64.2 | prism |
| 24 | infinity | 4.5 | air |  |
| 25 | infinity | 2.75 | 1.47200 / 55 | cover glass of the picture chip |
| 26 | infinity | 1.55 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 2.429735 | 1.883753E-06 | -3.060454E-09 | 2.69152E-12 | -1.704096E-15 |
| 2 | -1.097959 | -5.144892E-07 | -8.354796E-09 | -3.030524E-12 | 8.085546E-15 |
| 12 | -6006.527896 | -9.250468E-05 | 5.790455E-07 | -1.088606E-08 | 6.718634E-11 |
| 20 | 1.170151 | 5.679944E-06 | 8.160707E-09 | 8.28354E-12 | 1.159747E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.25 | mm | 0.03 | printed | below Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1: the patent prints the index 1.499091. Its other tables have 1.490901 for the same
  plastic, and only with that the printed focal length comes out, so two digits are swapped.
- Surface 7: the patent prints the index 0.84666, which no glass can have. It is 1.84666 (Abbe
  number 23.8), a well-known glass.
- The distance of the screen is not printed, so the object is at infinity here. Then the paraxial
  image is about 0.17 mm in front of the printed plane, which fits a screen less than a meter away.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
