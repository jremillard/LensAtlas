# Telecentric laser scanning lens, 71 mm, F/6

- lens: US5087987A/table-i
- source: US5087987A
- example: Table I, in text.md
- type: laser scanning lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 71.009
- f_number: 6.0
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for writing or reading with a laser beam that a turning mirror sweeps over a film, by 3M. The
beam comes from the mirror 28 mm in front of the lens and arrives nearly at right angles everywhere
on the film. The lens is corrected for three laser colors at once, 780, 830 and 890 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 28 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.309 | 3.76 | 1.80518 / 25.4 |  |
| 2 | -118.949 | 3.78 | air |  |
| 3 | -44.651 | 8.98 | 1.77250 / 49.7 |  |
| 4 | -35.608 | 0.51 | air |  |
| 5 | infinity | 8.13 | 1.74950 / 35.3 |  |
| 6 | -55.189 | 0.25 | air |  |
| 7 | 74.844 | 13.53 | 1.74100 / 52.7 |  |
| 8 | infinity | 8.65 | air |  |
| 9 | -175.668 | 5.39 | 1.80518 / 25.4 |  |
| 10 | 40.287 | 9.2 | 1.74100 / 52.7 |  |
| 11 | infinity | 3.01 | air |  |
| 12 | infinity | 4.6 | 1.76182 / 26.5 |  |
| 13 | 91.74 | 4.7 | 1.74100 / 52.7 |  |
| 14 | infinity | 59.51 | air |  |

Materials are index / Abbe number at the d line. The lens is meant for 780 to 890 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 71.009 | mm | 0.6 | printed | text, for 780 to 890 nm |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal length and image distance are for the laser light. At the d line, which the
  table is for, they come out 0.7 % and 1 % longer. An estimate from the Abbe numbers gives 70.3 to
  70.6 mm for 780 to 890 nm, so the printed value lies between.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
