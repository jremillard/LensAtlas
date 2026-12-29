# Wide-angle projection lens for a mirror chip, 7.14 mm, F/3.5

- lens: US7012758B2/example-9
- source: US7012758B2
- example: Example 9 (Table 25), in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.14
- f_number: 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide lens for a flat rear projection television with a chip of tiny mirrors (DMD), by Konica
Minolta. A long empty space for a mirror inside the lens bends the light, so that the box of the set
can be thin. The table runs from the screen to the chip.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 699 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.4482 | 2.3 | 1.6230 / 58.10 |  |
| 2 | 24.8647 | 7.8107 | air |  |
| 3 | 39.2802 | 1.7 | 1.6584 / 50.90 |  |
| 4 | 20.0139 | 6.5493 | air |  |
| 5 | 25.6996 | 2.5 | 1.5305 / 55.72 |  |
| 6 | 11.892 | 58.0282 | air | asphere |
| 7 | 88.418 | 2.4184 | 1.7552 / 27.50 |  |
| 8 | -117.869 | 0.6847 | air |  |
| 9 | 31.23 | 2.4112 | 1.5814 / 40.90 |  |
| 10 | 123.135 | 12.7398 | air |  |
| 11 | infinity | 0.5901 | air | stop |
| 12 | -27.6918 | 1 | 1.8061 / 33.30 |  |
| 13 | 29.6722 | 0.25 | air |  |
| 14 | 41.3196 | 2.9504 | 1.4875 / 70.40 |  |
| 15 | -17.8513 | 15.1824 | air |  |
| 16 | -132.455 | 1 | 1.8061 / 33.30 |  |
| 17 | 22.3135 | 6.1843 | 1.4875 / 70.40 |  |
| 18 | -27.4063 | 0.2 | air |  |
| 19 | 30.4105 | 3.8739 | 1.4875 / 70.40 |  |
| 20 | -222.224 | 0.2 | air |  |
| 21 | 80.8975 | 3.713 | 1.4970 / 81.20 |  |
| 22 | -40.6357 | 2.0082 | air |  |
| 23 | infinity | 21.41 | 1.5168 / 64.20 | prism |
| 24 | infinity | 3.5 | air |  |
| 25 | infinity | 3 | 1.5085 / 61.19 | cover glass of the picture chip |
| 26 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -0.88976 | -1.7115E-05 | -2.42336E-08 | -1.11192E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.14 | mm | 0.039 | printed | text above Table 25 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A flat mirror (in some examples a prism) in the long gap behind the third lens bends the light. A
  mirror changes nothing in the table and has no row in it.
- The calculated focal length is 0.5 % shorter than the printed one, by almost the same amount in
  Examples 1 to 9. The patent traces at the e line but prints the index at the d line; that explains
  only a part of it.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.2 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
