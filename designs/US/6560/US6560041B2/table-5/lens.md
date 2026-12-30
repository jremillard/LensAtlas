# Wide-angle projection lens for a mirror chip, 11.257 mm, F/2.75

- lens: US6560041B2/table-5
- source: US6560041B2
- example: Table 5, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.257
- f_number: 2.75
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for a rear projection television with a chip of tiny mirrors (DMD), by Hitachi. A
negative front group with an aspheric plastic lens and a positive rear part (retrofocus) leave 40 mm
of free space for the prism that sends the light to the chip. Three plastic lenses are aspheric. The
table runs from the screen to the chip.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.901 | 5 | 1.490901 / 58.0 | asphere |
| 2 | 27.806 | 5.99 | air | asphere |
| 3 | 36.686 | 2 | 1.62041 / 60.3 |  |
| 4 | 23.142 | 14.769 | air |  |
| 5 | 147.145 | 4.2 | 1.49091 / 58.0 | asphere |
| 6 | 15.898 | 17.55 | air | asphere |
| 7 | 37.324 | 4.504 | 1.84666 / 23.8 |  |
| 8 | -338.388 | 16.5 | air |  |
| 9 | infinity | 6.022 | air | stop |
| 10 | 148.21 | 2.88 | 1.48749 / 70.4 |  |
| 11 | -35.173 | 2.733 | air |  |
| 12 | -20.098 | 2 | 1.80518 / 25.5 |  |
| 13 | 23.125 | 5.217 | 1.48749 / 70.4 |  |
| 14 | -38.451 | 1.55 | air |  |
| 15 | 581.969 | 4.085 | 1.48749 / 70.4 |  |
| 16 | -44.686 | 1 | air |  |
| 17 | 115.239 | 7.073 | 1.58144 / 40.9 |  |
| 18 | -30.898 | 1 | air |  |
| 19 | -1723.784 | 5.117 | 1.49091 / 58.0 | asphere |
| 20 | -38.589 | 5 | air | asphere |
| 21 | infinity | 27 | 1.51680 / 64.2 | prism |
| 22 | infinity | 4.5 | air |  |
| 23 | infinity | 2.75 | 1.47200 / 55.0 | cover glass of the picture chip |
| 24 | infinity | 1.55 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -26.973907 | 1.268671E-05 | -1.40124E-08 | 9.599903E-12 | -3.473665E-15 |
| 2 | -0.043044 | 6.080164E-05 | 1.133503E-09 | -3.810279E-11 | 7.928239E-17 |
| 5 | -106.491112 | 4.681539E-06 | -1.235157E-07 | 4.670941E-10 | -7.569594E-13 |
| 6 | -0.719376 | 4.522386E-06 | -2.621143E-07 | 1.49897E-09 | -3.115547E-12 |
| 19 | 8181.53906 | -1.735505E-05 | -3.594589E-08 | 3.445454E-12 | -7.17339E-14 |
| 20 | 1.780692 | -5.749135E-06 | -3.207989E-08 | 3.733309E-11 | -9.642571E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.257 | mm | 0.03 | printed | below Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: with the numbers of this file the picture is blurred away from the axis. A number in
  the patent is probably misprinted. No single change is proven, so nothing was changed. A4 =
  6.080164E-06 on surface 2 would make it sharper.
- Surface 6: the patent prints K = -719376. With -0.719376 the light on the axis meets in one point
  (0.2 wavelengths); with the printed number the focus is 15 mm off. "0." is missing.
- The distance of the screen is not printed, so the object is at infinity here. Then the paraxial
  image is about 0.17 mm in front of the printed plane, which fits a screen less than a meter away.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.2 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
