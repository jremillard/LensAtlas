# Wide-angle projection lens for a mirror chip, 11.28 mm, F/2.75

- lens: US6560041B2/table-1
- source: US6560041B2
- example: Table 1, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.28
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
| 1 | 56.822 | 5 | 1.490901 / 58.0 | asphere |
| 2 | 24.186 | 12.13 | air | asphere |
| 3 | 59.369 | 2 | 1.62041 / 60.3 |  |
| 4 | 21.691 | 12.58 | air |  |
| 5 | -32.19 | 2 | 1.74400 / 44.9 |  |
| 6 | 31.969 | 4.46 | air |  |
| 7 | 298.82 | 4.99 | 1.84666 / 23.8 |  |
| 8 | -50.963 | 0.52 | air |  |
| 9 | 31.151 | 7.49 | 1.65412 / 39.6 |  |
| 10 | -144.61 | 23.39 | air |  |
| 11 | infinity | 7.6 | air | stop |
| 12 | -526.002 | 0.1 | 1.520200 / 52.0 | thin layer of resin, asphere |
| 13 | 5513.648 | 4.84 | 1.49700 / 81.6 |  |
| 14 | -12.03 | 0.5 | air |  |
| 15 | -12.099 | 2 | 1.75520 / 27.5 |  |
| 16 | 25.096 | 6.93 | 1.49700 / 81.6 |  |
| 17 | -24.778 | 0.51 | air |  |
| 18 | -85.7 | 5.52 | 1.49700 / 81.6 |  |
| 19 | -23.628 | 0.1 | 1.520200 / 52.0 | thin layer of resin |
| 20 | -26.797 | 0.5 | air | asphere |
| 21 | 186 | 6.04 | 1.84666 / 23.8 |  |
| 22 | -39.674 | 5 | air |  |
| 23 | infinity | 27 | 1.51680 / 64.2 | prism |
| 24 | infinity | 4.5 | air |  |
| 25 | infinity | 2.75 | 1.47200 / 55 | cover glass of the picture chip |
| 26 | infinity | 1.55 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 2.068172 | -9.034348E-07 | 2.14036E-09 | -1.175769E-12 | 2.708077E-16 |
| 2 | -1.161402 | -4.055402E-07 | -5.427E-10 | 8.850174E-12 | -1.234473E-14 |
| 12 | -6729.736862 | -4.477155E-05 | -1.779039E-07 | 1.971636E-09 | -1.147868E-11 |
| 20 | 1.456989 | 4.90962E-06 | 2.77052E-09 | 2.10359E-11 | 3.6095E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.28 | mm | 0.03 | printed | below Table 1 |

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
